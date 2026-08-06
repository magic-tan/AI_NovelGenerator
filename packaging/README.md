# Packaging

The product logo is kept in `assets/` at system-safe sizes. `icon.ico` is used
for Windows. macOS 15 and earlier use `assets/NovelGenerator.icns`, while
macOS 26 uses the compiled `assets/NovelGenerator.icon` asset so Finder does
not place the legacy icon on a gray compatibility tile.

## macOS DMG

Run on macOS from the project root:

```bash
.venv/bin/python -m pip install pyinstaller
.venv/bin/python scripts/build_package.py --target macos
```

The result is `dist/NovelGenerator-macOS.dmg`. The DMG is created as HFS+ for
compatibility with older macOS versions. The build copies the app to a clean
temporary directory, signs the complete bundle, and refuses to create a DMG if
strict signature verification fails.

Compiling the native macOS 26 icon requires Xcode 26. The checked-in **Build
macOS installers** workflow runs on macOS 26 and produces separate Apple
Silicon and Intel DMGs. Local builds without Xcode keep the legacy icon; pass
`--require-modern-icon` to make missing Xcode support a build error.

The default signature is ad-hoc. Set `MACOS_CODESIGN_IDENTITY` to a Developer ID
Application certificate name when producing a formally signed distribution.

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
