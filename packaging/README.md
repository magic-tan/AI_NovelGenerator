# Packaging

The product logo is kept in `assets/` at system-safe sizes. `icon.ico` is used
for Windows, while `assets/NovelGenerator.icns` is used for macOS.

## macOS DMG

Run on macOS from the project root:

```bash
.venv/bin/python -m pip install pyinstaller
.venv/bin/python scripts/build_package.py --target macos
```

The result is `dist/NovelGenerator-macOS.dmg`. The DMG is created as HFS+ for
compatibility with older macOS versions. The local build will try to ad-hoc sign
the app bundle, but if macOS refuses due to provenance metadata the script
removes the incomplete signature and still creates the DMG so packaging can
finish on this machine.

## Windows installer

PyInstaller does not cross-compile a native Windows executable from macOS.
Run the checked-in **Build Windows installer** GitHub Actions workflow, or run
the following on Windows with Python 3.11 and Inno Setup installed:

```powershell
python -m pip install -r requirements.txt pyinstaller
python scripts/build_package.py --target windows
iscc packaging/windows/NovelGenerator.iss
```

The installer is written to `dist/NovelGenerator-Windows-Setup.exe`.
