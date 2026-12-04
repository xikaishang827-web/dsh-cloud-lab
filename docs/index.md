# dsh-cloud-lab

平板（HarmonyOS）写代码、GitHub Actions 云端构建的演示站点。

## 能力清单

| 能力 | 状态 |
|---|---|
| CI：ruff + pytest（3.11 / 3.12） | 已跑通 |
| 云端计算：脚本执行 + 结果回写 | 已跑通 |
| Pages 网页预览 | 构建中 |
| Playwright 端到端测试 | 待加 |
| Postgres 集成测试 | 待加 |

## 工作方式

1. 平板本地写代码，push 到本仓库；
2. Actions 在 `ubuntu-latest` 上安装依赖、跑检查与测试；
3. 本工作流把 `docs/index.md` 渲染成 HTML 并发布到 Pages；
4. 平板通过网页地址查看结果，不依赖 PC、不依赖同一局域网。

## 为什么要这样

设备是 HarmonyOS 平板，沙箱内不能执行外部程序、缺少 C 扩展与图形环境；
把编译、测试、浏览器、数据库放到云端 runner，设备只做编排与验收。
