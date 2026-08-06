# novel_generator/project.py
# -*- coding: utf-8 -*-
"""当前小说项目的元数据管理：用于检测"参数变化 → 开始了一部新小说"。

工作区（filepath）下用一个轻量的隐藏文件 .novel_meta.json 记录"上次成功生成
架构时的主题/类型/章节数"。下次点"生成架构"时比对：若这些核心参数变了，就
认为用户想写一部新小说，由调用方触发归档 + 清空，避免新旧数据混淆。

此模块不依赖 utils 的归档/清空函数，只负责元数据的读写与比对。
"""
import json
import os
import time

from utils import has_novel_data

_META_FILENAME = ".novel_meta.json"


def _meta_path(filepath: str) -> str:
    return os.path.join(filepath, _META_FILENAME)


def load_novel_meta(filepath: str) -> dict:
    """读取当前项目的元数据；不存在或损坏时返回空 dict。"""
    path = _meta_path(filepath)
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_novel_meta(filepath: str, topic: str, genre: str, num_chapters: int) -> None:
    """记录本次架构生成的核心参数，作为下次"参数是否变化"的比对基准。"""
    if not filepath:
        return
    os.makedirs(filepath, exist_ok=True)
    data = {
        "topic": (topic or "").strip(),
        "genre": (genre or "").strip(),
        "num_chapters": int(num_chapters) if num_chapters else 0,
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    try:
        with open(_meta_path(filepath), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[save_novel_meta] 写入元数据失败: {e}")


def clear_novel_meta(filepath: str) -> None:
    """删除项目元数据（新建小说/手动归档后调用）。"""
    path = _meta_path(filepath)
    if os.path.exists(path):
        try:
            os.remove(path)
        except Exception:
            pass


def detect_param_change(
    filepath: str, topic: str, genre: str, num_chapters: int
) -> bool:
    """判断核心参数是否与已记录的元数据不同。

    返回 True 表示"这是一部新小说"（参数变了，或已有旧数据但还没有 meta 记录）。
    只有当 filepath 下确实存在旧小说数据时本函数的结论才有意义；调用方应先调用
    has_novel_data(filepath) 再调用本函数。
    """
    if not has_novel_data(filepath):
        # 工作区本就是空的，无所谓"变化"
        return False

    meta = load_novel_meta(filepath)
    # 有旧小说数据但没有 meta 记录（旧项目升级上来的）→ 视为需要归档重建
    if not meta:
        return True

    cur_topic = (topic or "").strip()
    cur_genre = (genre or "").strip()
    cur_num = int(num_chapters) if num_chapters else 0

    if cur_topic != meta.get("topic", ""):
        return True
    if cur_genre != meta.get("genre", ""):
        return True
    if cur_num != int(meta.get("num_chapters", 0) or 0):
        return True
    return False
