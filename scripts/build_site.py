from pathlib import Path

import markdown

root = Path(".")
docs = root / "docs"
site = root / "site"
site.mkdir(exist_ok=True)

md_text = (docs / "index.md").read_text(encoding="utf-8")
body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "toc"])

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>dsh-cloud-lab · 云端构建预览</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{ margin: 0; font: 16px/1.7 -apple-system, "HarmonyOS Sans SC", "PingFang SC", "Microsoft YaHei", sans-serif; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 40px 22px 12px; }}
  h1 {{ font-size: 2rem; margin: 0 0 4px; letter-spacing: .02em; }}
  h2 {{ margin-top: 2rem; border-left: 4px solid #3b82f6; padding-left: 10px; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: .95rem; }}
  th, td {{ border: 1px solid rgba(127,127,127,.35); padding: 8px 10px; text-align: left; }}
  code {{ background: rgba(127,127,127,.15); padding: 2px 5px; border-radius: 4px; }}
  .meta {{ color: #666; font-size: .9rem; }}
  footer {{ max-width: 760px; margin: 0 auto; padding: 24px 22px 48px; color: #777; font-size: .85rem; }}
  @media (prefers-color-scheme: dark) {{ .meta, footer {{ color: #999; }} }}
</style>
</head>
<body>
<main>{body}</main>
<footer>由 GitHub Actions 自动构建 · 平板端只负责写代码与验收</footer>
</body>
</html>
"""
(site / "index.html").write_text(html, encoding="utf-8")
print("built", site / "index.html", len(html), "bytes")
