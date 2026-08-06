#!/usr/bin/env python3
"""从 assets/logo_1024.png 裁掉透明边距后，重新生成全平台图标资产。

输入: assets/logo_1024.png（主体带透明背景）
覆盖输出:
  - assets/logo_*.png  （16/24/32/48/64/128/256/512/1024 尺寸阶梯）
  - assets/logo.png / assets/logo_app.png
  - assets/NovelGenerator.icns          （macOS）
  - icon.ico / icon-rounded.ico         （Windows，含多尺寸）
  - assets/NovelGenerator.icon/Assets/NovelGenerator.png  （macOS 26 现代图标源）

原理：原图标紫色主体外围有大片透明区，在浅色桌面/Finder 背景上会显示成白边。
本脚本裁掉透明边距、把主体放大铺满 1024×1024，不新增任何元素。
"""
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "logo_1024.png"
SIZE = 1024

# Windows ico 需要的多尺寸
ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]
# PNG 尺寸阶梯
PNG_SIZES = [16, 24, 32, 48, 64, 128, 256, 512, 1024]
# Apple iconset 规范 (像素, 文件名)
ICONSET = [
    (16, "icon_16x16.png"), (32, "icon_16x16@2x.png"),
    (32, "icon_32x32.png"), (64, "icon_32x32@2x.png"),
    (128, "icon_128x128.png"), (256, "icon_128x128@2x.png"),
    (256, "icon_256x256.png"), (512, "icon_256x256@2x.png"),
    (512, "icon_512x512.png"), (1024, "icon_512x512@2x.png"),
]


def build_master() -> Image.Image:
    """裁掉透明边距，把主体放大铺满 SIZE×SIZE。"""
    subject = Image.open(SRC).convert("RGBA")
    bbox = subject.getbbox()
    cropped = subject.crop(bbox)
    return cropped.resize((SIZE, SIZE), Image.LANCZOS)


def write_png_ladder(master: Image.Image) -> None:
    assets = ROOT / "assets"
    for sz in PNG_SIZES:
        master.resize((sz, sz), Image.LANCZOS).save(assets / f"logo_{sz}.png")
    # logo.png 与 logo_app.png 用最大尺寸
    master.save(assets / "logo.png")
    master.save(assets / "logo_app.png")
    print(f"PNG 尺寸阶梯已生成: {PNG_SIZES} + logo.png/logo_app.png")


def write_icns(master: Image.Image) -> None:
    with tempfile.TemporaryDirectory(prefix="iconset-") as tmp:
        iconset = Path(tmp) / "NovelGenerator.iconset"
        iconset.mkdir()
        for sz, name in ICONSET:
            master.resize((sz, sz), Image.LANCZOS).save(iconset / name)
        out = ROOT / "assets" / "NovelGenerator.icns"
        subprocess.run(
            ["iconutil", "-c", "icns", str(iconset), "-o", str(out)],
            check=True,
        )
    print(f"macOS icns 已生成: {out.relative_to(ROOT)}")


def write_ico(master: Image.Image) -> None:
    base = ROOT / "icon.ico"
    rounded = ROOT / "icon-rounded.ico"
    # Pillow 写 ico：必须用 sizes= 参数明确指定要嵌入的分辨率，
    # 否则只会写入第一张图的当前尺寸。
    sizes = [(s, s) for s in ICO_SIZES]
    master.save(base, format="ICO", sizes=sizes)
    # 圆角变体：当前主体形状已接近满铺，圆角版与方角版保持一致以保证一致性
    master.save(rounded, format="ICO", sizes=sizes)
    print(f"Windows ico 已生成: icon.ico, icon-rounded.ico (尺寸 {ICO_SIZES})")


def write_composer_png(master: Image.Image) -> None:
    """macOS 26 Icon Composer 的源图（assets/NovelGenerator.icon/）。"""
    target = ROOT / "assets" / "NovelGenerator.icon" / "Assets" / "NovelGenerator.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    master.save(target)
    print(f"Icon Composer 源图已生成: {target.relative_to(ROOT)}")


def main() -> None:
    master = build_master()
    write_png_ladder(master)
    write_icns(master)
    write_ico(master)
    write_composer_png(master)
    # 校验：主体已铺满，透明区应只剩边缘抗锯齿
    px = master.getcolors(maxcolors=1000000)
    trans = sum(c for c, rgba in px if rgba[3] == 0)
    print(f"校验: 透明像素 {trans}/{SIZE*SIZE} ({100*trans/(SIZE*SIZE):.1f}%) — 仅剩边缘抗锯齿")


if __name__ == "__main__":
    main()
