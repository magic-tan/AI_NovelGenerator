# ui/localization.py
# -*- coding: utf-8 -*-
"""Runtime localization for the existing Tk widget tree.

The generator's prompt language is separate from the UI language.  This module
keeps the two concerns independent while allowing a completed window to switch
languages without rebuilding widgets or changing their layout.
"""

from __future__ import annotations

import re
from tkinter import TclError
from typing import Iterable

import customtkinter as ctk


# Chinese is the source language used by the existing UI modules.  English
# translations are intentionally short so the original grid geometry remains
# unchanged at the current window size.
TEXT_PAIRS = {
    "小说生成器工作室": "Novel Generator Studio",
    "界面主题：": "Appearance:",
    "浅色": "Light",
    "深色": "Dark",
    "主要功能": "Main Functions",
    "小说架构": "Novel Architecture",
    "章节蓝图": "Chapter Blueprint",
    "角色状态": "Character State",
    "全局总结": "Global Summary",
    "章节管理": "Chapters Manage",
    "其他设置": "Other Settings",
    "LLM 模型设置": "LLM Model settings",
    "Embedding 设置": "Embedding settings",
    "配置选择": "Config choose",
    "代理设置": "Proxy setting",
    "切换到英文": "Switch to English",
    "切换到中文": "Switch to Chinese",
    "to English mode": "Switch to Chinese",
    "to Chinese mode": "Switch to English",
    "输出日志 (只读)": "Output log (read-only)",
    "批量生成": "Batch Generate",
    "步骤1 · 生成架构": "1 · Architecture",
    "步骤2 · 生成目录": "2 · Blueprint",
    "步骤3 · 生成草稿": "3 · Draft",
    "步骤4 · 定稿章节": "4 · Finalize",
    "一致性审校": "Consistency check",
    "导入知识库": "Import knowledge",
    "清空向量库": "Clear vector store",
    "查看剧情要点": "Plot points",
    "角色库": "Role library",
    "加载 Novel_architecture.txt": "Load Novel_architecture.txt",
    "加载 Novel_directory.txt": "Load Novel_directory.txt",
    "加载 character_state.txt": "Load character_state.txt",
    "加载 global_summary.txt": "Load global_summary.txt",
    "保存修改": "Save changes",
    "上一章": "Previous chapter",
    "下一章": "Next chapter",
    "<< 上一章": "‹ Previous chapter",
    "下一章 >>": "Next chapter ›",
    "刷新章节列表": "Refresh chapter list",
    "主题：": "Topic:",
    "类型：": "Genre:",
    "章节数 & 每章字数:": "Chapters & words/chapter:",
    "章节数:": "Chapters:",
    "每章字数:": "Words/chapter:",
    "保存路径:": "Output path:",
    "浏览...": "Browse...",
    "章节号:": "Chapter no.:",
    "内容指导:": "Guidance:",
    "核心人物:": "Core characters:",
    "关键道具:": "Key items:",
    "空间坐标:": "Scene location:",
    "时间压力:": "Time constraint:",
    "当前配置": "Current config",
    "新增": "Add",
    "重命名": "Rename",
    "删除": "Delete",
    "保存": "Save",
    "接口格式:": "Interface:",
    "模型名称:": "Model:",
    "随机性:": "Temperature:",
    "最大令牌数:": "Max Tokens:",
    "超时（秒）:": "Timeout (sec):",
    "测试配置": "Test configuration",
    "Embedding 接口格式:": "Embedding interface:",
    "Embedding Model Name:": "Embedding model:",
    "Retrieval Top-K:": "Retrieval Top-K:",
    "生成架构所用大模型": "Architecture model",
    "生成大目录所用大模型": "Blueprint model",
    "生成草稿所用大模型": "Draft model",
    "定稿章节所用大模型": "Final chapter model",
    "一致性审校所用大模型": "Consistency model",
    "保存配置": "Save config",
    "刷新配置": "Refresh config",
    "保存代理设置": "Save proxy settings",
    "webdav设置": "WebDAV settings",
    "Webdav用户名": "WebDAV username",
    "Webdav密码": "WebDAV password",
    "测试连接": "Test connection",
    "备份": "Backup",
    "恢复": "Restore",
    "选择": "Select",
    "取消": "Cancel",
    "确认使用": "Use this",
    "取消请求": "Cancel request",
    "起始章节:": "Start chapter:",
    "结束章节:": "End chapter:",
    "期望字数:": "Target words:",
    "最低字数:": "Minimum words:",
    "低于最低字数时自动扩写": "Auto-expand below minimum",
    "确认": "Confirm",
    "取消选择": "Clear selection",
    "全选": "Select all",
    "反选": "Invert selection",
    "导入角色": "Import roles",
    "删除选中": "Delete selected",
    "移动角色": "Move roles",
}

ZH_TO_EN = dict(TEXT_PAIRS)
EN_TO_ZH = {english: chinese for chinese, english in TEXT_PAIRS.items()}

_COUNT_PATTERNS = (
    (re.compile(r"^字数：([0-9,]+)$"), "Words: {count}"),
    (re.compile(r"^Words: ([0-9,]+)$"), "字数：{count}"),
    (
        re.compile(r"^本章内容（可编辑）\s+字数：([0-9,]+)$"),
        "Chapter content (editable)  Words: {count}",
    ),
    (
        re.compile(r"^Chapter content \(editable\)\s+Words: ([0-9,]+)$"),
        "本章内容（可编辑）  字数：{count}",
    ),
)


def translate_text(value: str, english: bool) -> str:
    """Translate a static label or a known word-count label."""
    if not isinstance(value, str):
        return value

    for pattern, template in _COUNT_PATTERNS:
        match = pattern.match(value)
        if match:
            count = match.group("count") if "count" in pattern.groupindex else match.group(1)
            # The first/third patterns are Chinese source labels.
            source_is_chinese = pattern.pattern.startswith("^字数") or pattern.pattern.startswith("^本章")
            if english == source_is_chinese:
                return template.format(count=count)
            return value

    source = EN_TO_ZH.get(value, value)
    if english:
        return ZH_TO_EN.get(source, value)
    return source


def _translate_tabview(tabview: ctk.CTkTabview, english: bool) -> None:
    for current_name in list(tabview._name_list):
        chinese_name = EN_TO_ZH.get(current_name, current_name)
        target_name = ZH_TO_EN.get(chinese_name, chinese_name) if english else chinese_name
        if current_name != target_name:
            was_current = tabview._current_name == current_name
            tabview.rename(current_name, target_name)
            # CustomTkinter's rename() updates the tab dictionary but leaves
            # _current_name untouched; keep the segmented control navigable.
            if was_current:
                tabview._current_name = target_name


def _iter_children(widget) -> Iterable:
    for child in widget.winfo_children():
        yield child


def _translate_tree(widget, english: bool) -> None:
    if isinstance(widget, ctk.CTkTabview):
        _translate_tabview(widget, english)
        segmented_button = widget._segmented_button
        for child in _iter_children(widget):
            if child is not segmented_button:
                _translate_tree(child, english)
        return

    if isinstance(widget, ctk.CTkSegmentedButton):
        try:
            values = tuple(widget.cget("values"))
            translated_values = tuple(translate_text(value, english) for value in values)
            current_value = widget.get()
            if values != translated_values:
                widget.configure(values=translated_values)
                if current_value:
                    widget.set(translate_text(current_value, english))
        except (KeyError, AttributeError, ValueError, TclError):
            pass

    try:
        current_text = widget.cget("text")
    except (KeyError, AttributeError, ValueError, TclError):
        current_text = None
    if isinstance(current_text, str) and current_text:
        translated = translate_text(current_text, english)
        if translated != current_text:
            widget.configure(text=translated)

    try:
        placeholder = widget.cget("placeholder_text")
    except (KeyError, AttributeError, ValueError, TclError):
        placeholder = None
    if isinstance(placeholder, str) and placeholder:
        translated_placeholder = translate_text(placeholder, english)
        if translated_placeholder != placeholder:
            widget.configure(placeholder_text=translated_placeholder)

    for child in _iter_children(widget):
        _translate_tree(child, english)


def localize_ui(gui, english: bool) -> None:
    """Localize the existing window in-place, preserving widget geometry."""
    _translate_tree(gui.master, english)
    gui.master.title(
        "Novel Generator Studio" if english else "小说生成器工作室"
    )
    gui.english_mode_btn.configure(
        text="Switch to Chinese" if english else "切换到英文"
    )
