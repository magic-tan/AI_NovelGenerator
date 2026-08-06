"""PyInstaller runtime hook: 在解释器启动最早期切换工作目录到可写位置。

背景：app 用相对路径写 app.log、读 config.json、输出小说文件等。开发时工作
目录是项目根目录（可写）；但打包成 .app / .exe 后通过双击启动时，工作目录是
只读位置（macOS 的 '/'，Windows 的安装目录），导致：
  - OSError: Read-only file system: '/app.log'（启动即崩溃）
  - 或 config.json 读写失败

此 hook 在任何应用代码 import 之前运行，把 cwd 切到用户主目录下的可写工作区。
app 首次启动时若 config.json 不存在，会自动生成默认配置（key 为空，需用户在
界面填写自己的 API Key）——这是"壳"程序的预期行为，用户的 Key 只存在本机。
开发模式（非打包）下不执行，保持原有行为。

用户数据目录：
  macOS: ~/Documents/NovelGenerator
  Windows: %USERPROFILE%/Documents/NovelGenerator
  其它: ~/NovelGenerator
"""
import os
import sys

# 只在 PyInstaller 打包环境内生效
if getattr(sys, "frozen", False):
    home = os.path.expanduser("~")
    docs = os.path.join(home, "Documents", "NovelGenerator")
    _work_dir = docs
    try:
        os.makedirs(_work_dir, exist_ok=True)
        os.chdir(_work_dir)
    except OSError:
        # 退化方案：退到用户主目录
        os.chdir(home)
