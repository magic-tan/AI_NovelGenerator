# -*- mode: python ; coding: utf-8 -*-
"""Cross-platform PyInstaller spec for Novel Generator Studio."""

from pathlib import Path
import sys

import customtkinter
from PyInstaller.utils.hooks import collect_all


PROJECT_ROOT = Path("main.py").resolve().parent
datas = []
binaries = []
hiddenimports = [
    "typing_extensions",
    "langchain_openai",
    "openai",
    "google.genai",
    "google",
    "nltk",
    "pydantic",
    "pydantic.deprecated.decorator",
    "tiktoken_ext.openai_public",
    "tiktoken_ext",
    "chromadb.utils.embedding_functions.onnx_mini_lm_l6_v2",
]

chromadb_datas, chromadb_binaries, chromadb_hiddenimports = collect_all("chromadb")
datas += chromadb_datas
binaries += chromadb_binaries
hiddenimports += chromadb_hiddenimports

# Runtime assets include the supplied logo and the native window icon.
datas.append((str(PROJECT_ROOT / "assets"), "assets"))
customtkinter_dir = Path(customtkinter.__file__).resolve().parent
datas.append((str(customtkinter_dir), "customtkinter"))

is_macos = sys.platform == "darwin"
icon_path = PROJECT_ROOT / ("assets/NovelGenerator.icns" if is_macos else "icon.ico")

a = Analysis(
    [str(PROJECT_ROOT / "main.py")],
    pathex=[str(PROJECT_ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[str(PROJECT_ROOT / "scripts" / "runtime_hook.py")],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="NovelGenerator",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(icon_path),
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="NovelGenerator",
)

if is_macos:
    app = BUNDLE(
        coll,
        name="Novel Generator.app",
        icon=str(icon_path),
        bundle_identifier="com.ai.novelgenerator.studio",
        version="1.5.0",
    )
