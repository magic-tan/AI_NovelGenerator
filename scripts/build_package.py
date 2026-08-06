#!/usr/bin/env python3
"""Build the platform-native application bundle from main.spec."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
MODERN_MACOS_ICON = ROOT / "assets" / "NovelGenerator.icon"


def run(*args: str) -> None:
    print("+", " ".join(args))
    subprocess.run(args, cwd=ROOT, check=True)


def deep_merge(target: dict, source: dict) -> None:
    """Merge nested plist dictionaries without dropping PyInstaller keys."""
    for key, value in source.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            deep_merge(target[key], value)
        else:
            target[key] = value


def find_actool() -> bool:
    result = subprocess.run(
        ("xcrun", "--find", "actool"),
        cwd=ROOT,
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def compile_modern_macos_icon(app_path: Path, required: bool) -> None:
    """Compile the macOS 26 Icon Composer asset into the app bundle."""
    if not MODERN_MACOS_ICON.exists():
        message = (
            f"The macOS 26 Icon Composer asset is missing at {MODERN_MACOS_ICON}. "
            "The legacy .icns icon will still work on older macOS releases."
        )
        if required:
            raise FileNotFoundError(message)
        print(f"Warning: {message}")
        return
    if not find_actool():
        message = (
            "Xcode 26 is required to compile the macOS 26 Icon Composer asset. "
            "The legacy .icns icon will still work on older macOS releases."
        )
        if required:
            raise RuntimeError(message)
        print(f"Warning: {message}")
        return

    resources_path = app_path / "Contents" / "Resources"
    info_path = app_path / "Contents" / "Info.plist"
    with tempfile.TemporaryDirectory(prefix="novel-generator-icon-") as temp_dir:
        partial_info = Path(temp_dir) / "icon-partial.plist"
        run(
            "xcrun",
            "actool",
            str(MODERN_MACOS_ICON),
            "--compile",
            str(resources_path),
            "--output-format",
            "human-readable-text",
            "--notices",
            "--warnings",
            "--errors",
            "--output-partial-info-plist",
            str(partial_info),
            "--app-icon",
            "NovelGenerator",
            "--include-all-app-icons",
            "--enable-on-demand-resources",
            "NO",
            "--development-region",
            "en",
            "--target-device",
            "mac",
            "--minimum-deployment-target",
            "26.0",
            "--platform",
            "macosx",
        )

        with info_path.open("rb") as info_file:
            info = plistlib.load(info_file)
        with partial_info.open("rb") as partial_file:
            partial = plistlib.load(partial_file)
        deep_merge(info, partial)
        with info_path.open("wb") as info_file:
            plistlib.dump(info, info_file)

    # Keep the original .icns for macOS 15 and earlier. actool owns only the
    # modern Assets.car payload and the additional plist declarations.
    shutil.copy2(
        ROOT / "assets" / "NovelGenerator.icns",
        resources_path / "NovelGenerator.icns",
    )


def sign_app_bundle(app_path: Path, identity: str) -> None:
    """Sign a PyInstaller .app from the inside out.

    `codesign --deep` is deprecated and on macOS 26 leaves nested frameworks
    (e.g. Python.framework) unsigned, which makes Gatekeeper reject the launch
    with "invalid resource directory". Sign each .so/.dylib and framework
    first, then the outer bundle — Apple's recommended order.
    """
    # 1. dynamic libraries and extensions
    for item in app_path.rglob("*"):
        if item.is_file() and item.suffix in {".so", ".dylib"}:
            run("codesign", "--force", "--sign", identity, str(item))

    # 2. Python frameworks (sign inner binaries first, then the framework)
    for framework in [*app_path.glob("Contents/Frameworks/*.framework"),
                      *app_path.glob("Contents/Resources/*.framework")]:
        for inner in framework.rglob("*"):
            if inner.is_file() and inner.stat().st_mode & 0o111:
                run("codesign", "--force", "--sign", identity, str(inner))
        run("codesign", "--force", "--sign", identity, str(framework))

    # 3. outer bundle
    run("codesign", "--force", "--sign", identity, str(app_path))

    run("codesign", "--verify", "--deep", "--strict", "--verbose=2", str(app_path))


def create_signed_macos_dmg(app_path: Path, dmg_path: Path) -> None:
    """Sign a metadata-clean staging copy and package only that verified app."""
    with tempfile.TemporaryDirectory(prefix="novel-generator-package-") as temp_dir:
        clean_app = Path(temp_dir) / app_path.name
        # ditto with --noextattr/--noqtn/--noacl strips macOS 26 protected
        # provenance metadata that otherwise breaks ad-hoc signing.
        run(
            "ditto",
            "--norsrc",
            "--noextattr",
            "--noqtn",
            "--noacl",
            str(app_path),
            str(clean_app),
        )
        run("xattr", "-cr", str(clean_app))

        identity = os.environ.get("MACOS_CODESIGN_IDENTITY", "-")
        sign_app_bundle(clean_app, identity)

        run(
            "hdiutil",
            "create",
            "-volname",
            "Novel Generator",
            "-fs",
            "HFS+",
            "-srcfolder",
            str(clean_app),
            "-ov",
            "-format",
            "UDZO",
            str(dmg_path),
        )


def build(target: str, require_modern_icon: bool = False) -> None:
    if target not in {"macos", "windows"}:
        raise SystemExit("target must be 'macos' or 'windows'")

    expected_platform = "darwin" if target == "macos" else "win32"
    if target == "macos" and sys.platform != expected_platform:
        raise SystemExit("macOS builds must run on macOS")
    if target == "windows" and sys.platform != expected_platform:
        raise SystemExit("Windows artifacts require a Windows runner; use the checked-in CI workflow.")

    run(sys.executable, "-m", "PyInstaller", "--clean", "--noconfirm", "main.spec")

    if target == "macos":
        app_path = DIST / "Novel Generator.app"
        dmg_path = DIST / "NovelGenerator-macOS.dmg"
        if not app_path.exists():
            raise FileNotFoundError(app_path)
        compile_modern_macos_icon(app_path, require_modern_icon)
        create_signed_macos_dmg(app_path, dmg_path)
        print(f"Created {dmg_path}")
    else:
        print(f"Created {DIST / 'NovelGenerator'}; run packaging/windows/NovelGenerator.iss with Inno Setup for the installer.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", choices=("macos", "windows"), required=True)
    parser.add_argument(
        "--require-modern-icon",
        action="store_true",
        help="fail the macOS build unless Xcode can compile the macOS 26 icon",
    )
    args = parser.parse_args()
    build(args.target, require_modern_icon=args.require_modern_icon)
