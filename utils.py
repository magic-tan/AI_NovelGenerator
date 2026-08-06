# utils.py
# -*- coding: utf-8 -*-
import os
import re
import json
import shutil
import time

def read_file(filename: str) -> str:
    """读取文件的全部内容，若文件不存在或异常则返回空字符串。"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return ""
    except Exception as e:
        print(f"[read_file] 读取文件时发生错误: {e}")
        return ""

def append_text_to_file(text_to_append: str, file_path: str):
    """在文件末尾追加文本(带换行)。若文本非空且无换行，则自动加换行。"""
    if text_to_append and not text_to_append.startswith('\n'):
        text_to_append = '\n' + text_to_append

    try:
        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(text_to_append)
    except IOError as e:
        print(f"[append_text_to_file] 发生错误：{e}")

def clear_file_content(filename: str):
    """清空指定文件内容。"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            pass
    except IOError as e:
        print(f"[clear_file_content] 无法清空文件 '{filename}' 的内容：{e}")

def save_string_to_txt(content: str, filename: str):
    """将字符串保存为 txt 文件（覆盖写）。"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
    except Exception as e:
        print(f"[save_string_to_txt] 保存文件时发生错误: {e}")

def save_data_to_json(data: dict, file_path: str) -> bool:
    """将数据保存到 JSON 文件。"""
    try:
        with open(file_path, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)
        return True
    except Exception as e:
        print(f"[save_data_to_json] 保存数据到JSON文件时出错: {e}")

def get_word_count(text: str) -> int:
    """
    根据 config_manager.IS_ENGLISH 计算字数。
    如果是英文模式，按单词（空格分隔）计算；
    如果是中文模式，按字符数计算。
    """
    try:
        import config_manager
        is_english = getattr(config_manager, 'IS_ENGLISH', False)
    except ImportError:
        is_english = False

    if not text:
        return 0
    if is_english:
        # 英文模式：按单词计算
        return len(text.split())
    else:
        # 中文模式：按字符数计算
        return len(text)


# ---------------------------------------------------------------------------
# 小说项目管理：归档旧小说 + 清空工作区
#
# 一部小说在 filepath 下产生的数据文件/目录清单（归档与清空共用）。
# archive/ 与 .novel_meta.json 不在此清单内：归档目录永久保留，元数据由
# novel_generator/project.py 单独管理。
# ---------------------------------------------------------------------------
NOVEL_DATA_NAMES = [
    "Novel_architecture.txt",
    "Novel_directory.txt",
    "partial_architecture.json",
    "character_state.txt",
    "global_summary.txt",
    "plot_arcs.txt",
    "chapters",
    "vectorstore",
    "角色库",
]

# 文件名非法字符（跨平台），归档目录命名时清洗用
_INVALID_NAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def _safe_label(label: str, fallback: str = "novel") -> str:
    """把任意主题字符串清洗成可作目录名的标签（最长 30 字符）。"""
    label = (label or "").strip()
    label = _INVALID_NAME_CHARS.sub("_", label)
    label = label.replace(os.sep, "_").strip(" ._")
    if not label:
        label = fallback
    return label[:30]


def has_novel_data(filepath: str) -> bool:
    """检查 filepath 下是否存在任何小说数据文件（用于判断是否已有旧小说）。"""
    if not filepath or not os.path.isdir(filepath):
        return False
    for name in NOVEL_DATA_NAMES:
        if os.path.exists(os.path.join(filepath, name)):
            return True
    return False


def archive_novel(filepath: str, label: str = "") -> str | None:
    """把当前小说数据归档到 filepath/archive/<label>_<时间戳>/。

    若没有任何小说数据则返回 None（无需归档）。否则移动（非复制）实际存在的
    数据文件/目录到归档子目录，返回归档目录路径。
    """
    if not filepath or not os.path.isdir(filepath):
        return None
    if not has_novel_data(filepath):
        return None

    stamp = time.strftime("%Y%m%d_%H%M%S")
    archive_root = os.path.join(filepath, "archive")
    dest = os.path.join(archive_root, f"{_safe_label(label)}_{stamp}")
    os.makedirs(dest, exist_ok=True)

    for name in NOVEL_DATA_NAMES:
        src = os.path.join(filepath, name)
        if os.path.exists(src):
            try:
                shutil.move(src, os.path.join(dest, name))
            except Exception as e:
                print(f"[archive_novel] 归档 {name} 失败: {e}")
    return dest


def clear_novel_workspace(filepath: str) -> None:
    """删除 filepath 下所有小说数据文件/目录（清空工作区，但不动 archive/）。"""
    if not filepath or not os.path.isdir(filepath):
        return
    for name in NOVEL_DATA_NAMES:
        src = os.path.join(filepath, name)
        if not os.path.exists(src):
            continue
        try:
            if os.path.isdir(src):
                shutil.rmtree(src)
            else:
                os.remove(src)
        except Exception as e:
            print(f"[clear_novel_workspace] 删除 {name} 失败: {e}")

