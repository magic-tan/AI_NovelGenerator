"""PyInstaller runtime hook: 在解释器启动最早期切换工作目录到可写位置。

背景：app 用相对路径写 app.log 等文件（novel_generator/common.py 等 5 处
logging.basicConfig(filename='app.log')）。开发时工作目录是项目根目录（可写），
但打包成 .app 后通过 Finder/LaunchServices 双击启动时，工作目录是 '/'（只读），
导致 'OSError: [Errno 30] Read-only file system: /app.log' 启动即崩溃。

此 hook 在任何应用代码 import 之前运行，把 cwd 切到用户主目录下的可写工作区。
开发模式（非打包）下不执行，保持原有行为。
"""
import os
import sys

# 只在 PyInstaller 打包环境内生效
if getattr(sys, "frozen", False):
    _work_dir = os.path.join(os.path.expanduser("~"), "Documents", "NovelGenerator")
    try:
        os.makedirs(_work_dir, exist_ok=True)
        os.chdir(_work_dir)
    except OSError:
        # 退化方案：退到用户主目录
        os.chdir(os.path.expanduser("~"))
