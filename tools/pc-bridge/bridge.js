#!/usr/bin/env node
/**
 * DSH PC bridge — a tiny HTTP service that runs one command per request.
 * Bind 0.0.0.0 so the tablet can reach it over the LAN; every call needs the token.
 */
const http = require('node:http')
const { spawn } = require('node:child_process')
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')

const PORT = Number(process.env.BRIDGE_PORT || 7788)
const HOST = process.env.BRIDGE_HOST || '0.0.0.0'
const TOKEN_FILE = path.join(__dirname, 'token.txt')
const TOKEN = (process.env.BRIDGE_TOKEN || (fs.existsSync(TOKEN_FILE) ? fs.readFileSync(TOKEN_FILE, 'utf8') : '')).trim()
const MAX_OUT = 256 * 1024
const SHELLS = {
  powershell: (cmd) => ['powershell', ['-NoProfile', '-NonInteractive', '-Command', cmd]],
  cmd: (cmd) => ['cmd', ['/d', '/s', '/c', cmd]],
  python: (cmd) => ['python', ['-c', cmd]],
  node: (cmd) => ['node', ['-e', cmd]],
}

if (!TOKEN) {
  console.error('bridge: no token (set BRIDGE_TOKEN or create token.txt)')
  process.exit(1)
}

function json(res, code, body) {
  const data = Buffer.from(JSON.stringify(body))
  res.writeHead(code, { 'content-type': 'application/json; charset=utf-8', 'content-length': data.length })
  res.end(data)
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = []
    let size = 0
    req.on('data', (c) => {
      size += c.length
      if (size > 1 << 20) { reject(new Error('body too large')); req.destroy(); return }
      chunks.push(c)
    })
    req.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')))
    req.on('error', reject)
  })
}

function run(spec) {
  return new Promise((resolve) => {
    const shell = SHELLS[spec.shell || 'powershell']
    if (!shell) return resolve({ code: -1, stdout: '', stderr: `unknown shell: ${spec.shell}`, duration_ms: 0 })
    const [file, args] = shell(String(spec.cmd || ''))
    const started = Date.now()
    const child = spawn(file, args, {
      cwd: spec.cwd && fs.existsSync(spec.cwd) ? spec.cwd : os.homedir(),
      windowsHide: true,
      env: process.env,
    })
    let out = ''
    let err = ''
    let killed = false
    const cap = (s, chunk) => (s.length >= MAX_OUT ? s : s + chunk.toString('utf8')).slice(0, MAX_OUT)
    child.stdout.on('data', (c) => { out = cap(out, c) })
    child.stderr.on('data', (c) => { err = cap(err, c) })
    const timer = setTimeout(() => { killed = true; child.kill() }, Math.min(Number(spec.timeout_ms) || 120000, 600000))
    child.on('error', (e) => {
      clearTimeout(timer)
      resolve({ code: -1, stdout: out, stderr: `${err}${e.message}`, duration_ms: Date.now() - started })
    })
    child.on('close', (code) => {
      clearTimeout(timer)
      resolve({ code: code ?? -1, stdout: out, stderr: err, duration_ms: Date.now() - started, timed_out: killed || undefined })
    })
  })
}

const server = http.createServer(async (req, res) => {
  if (req.method === 'GET' && req.url === '/health') {
    return json(res, 200, { ok: true, host: os.hostname(), user: os.userInfo().username, platform: process.platform, pid: process.pid })
  }
  if (req.method === 'POST' && req.url === '/run') {
    if ((req.headers['x-bridge-token'] || '') !== TOKEN) return json(res, 401, { ok: false, error: 'bad token' })
    let spec
    try { spec = JSON.parse(await readBody(req)) } catch (e) { return json(res, 400, { ok: false, error: `bad json: ${e.message}` }) }
    const result = await run(spec)
    return json(res, 200, { ok: result.code === 0, ...result })
  }
  return json(res, 404, { ok: false, error: 'not found' })
})

server.listen(PORT, HOST, () => {
  console.log(`dsh-bridge listening on ${HOST}:${PORT} as ${os.userInfo().username}@${os.hostname()}`)
})
