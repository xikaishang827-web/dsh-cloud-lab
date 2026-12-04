# dsh-cloud-lab

DSH 平板（HarmonyOS）的云端构建/测试沙箱。设备端只负责写代码和验收，编译、测试、浏览器与数据库放到 GitHub Actions。

- `.github/workflows/ci.yml`：push / 手动触发，ruff + pytest（3.11/3.12 矩阵），上传测试报告。
- `.github/workflows/compute.yml`：手动触发，在云 runner 上执行脚本，并把结果提交回仓库（push 使用内置 GITHUB_TOKEN，不会触发循环）。
