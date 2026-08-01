# ui/theme.py
# -*- coding: utf-8 -*-
"""Central visual theme for the desktop application."""

import customtkinter as ctk
from customtkinter import ThemeManager


# Paired values are ordered as (light mode, dark mode).  Purple is reserved
# for primary actions and state, while the workspace itself stays neutral.
SURFACE_BORDER = ("#D4D4DB", "#38383F")
PRIMARY = ("#7153C7", "#8666D8")
PRIMARY_HOVER = ("#6042B4", "#9B82E6")
DANGER = ("#C2415A", "#E26D85")
DANGER_HOVER = ("#9F2440", "#C94E6B")
QUIET_HOVER = ("#EEEDEF", "#2D2D33")
QUIET_TEXT = ("#5C5C66", "#BCBBC4")
BUTTON_SURFACE = ("#E1E1E7", "#34343B")
BUTTON_HOVER = ("#D4D4DD", "#46464F")
BUTTON_BORDER = ("#BDBDC7", "#5A5A64")


_THEME_OVERRIDES = {
    "CTk": {
        "fg_color": ["#F4F4F6", "#171719"],
    },
    "CTkToplevel": {
        "fg_color": ["#F4F4F6", "#171719"],
    },
    "CTkFrame": {
        "corner_radius": 8,
        "fg_color": ["#EDEDEF", "#222225"],
        "top_fg_color": ["#FFFFFF", "#29292D"],
        "border_color": list(SURFACE_BORDER),
    },
    "CTkButton": {
        "corner_radius": 8,
        "border_width": 1,
        "fg_color": list(BUTTON_SURFACE),
        "hover_color": list(BUTTON_HOVER),
        "border_color": list(BUTTON_BORDER),
        "text_color": ["#292A31", "#F1F1F3"],
        "text_color_disabled": ["#96969F", "#777881"],
    },
    "CTkLabel": {
        "text_color": ["#25262C", "#F1F1F3"],
    },
    "CTkEntry": {
        "corner_radius": 8,
        "border_width": 1,
        "fg_color": ["#FFFFFF", "#1B1B1E"],
        "border_color": list(SURFACE_BORDER),
        "text_color": ["#25262C", "#F1F1F3"],
        "placeholder_text_color": ["#777881", "#9899A2"],
    },
    "CTkCheckBox": {
        "corner_radius": 6,
        "border_width": 2,
        "fg_color": list(PRIMARY),
        "border_color": ["#95959F", "#666770"],
        "hover_color": list(PRIMARY_HOVER),
        "checkmark_color": ["#FFFFFF", "#FFFFFF"],
        "text_color": ["#25262C", "#F1F1F3"],
        "text_color_disabled": ["#8B8C95", "#777881"],
    },
    "CTkSwitch": {
        "fg_color": ["#C9C9D0", "#4A4B53"],
        "progress_color": list(PRIMARY),
        "button_color": ["#FFFFFF", "#E3E3E7"],
        "button_hover_color": ["#F5F5F7", "#FFFFFF"],
        "text_color": ["#25262C", "#F1F1F3"],
        "text_color_disabled": ["#8B8C95", "#777881"],
    },
    "CTkRadioButton": {
        "fg_color": list(PRIMARY),
        "border_color": ["#95959F", "#666770"],
        "hover_color": list(PRIMARY_HOVER),
        "text_color": ["#25262C", "#F1F1F3"],
        "text_color_disabled": ["#8B8C95", "#777881"],
    },
    "CTkProgressBar": {
        "fg_color": ["#DCDCE1", "#3A3B43"],
        "progress_color": list(PRIMARY),
        "border_color": list(SURFACE_BORDER),
    },
    "CTkSlider": {
        "fg_color": ["#DCDCE1", "#3A3B43"],
        "progress_color": ["#A58AE8", "#B79CF4"],
        "button_color": list(PRIMARY),
        "button_hover_color": list(PRIMARY_HOVER),
    },
    "CTkOptionMenu": {
        "corner_radius": 8,
        "fg_color": ["#FFFFFF", "#1B1B1E"],
        "button_color": list(PRIMARY),
        "button_hover_color": list(PRIMARY_HOVER),
        "text_color": ["#25262C", "#F1F1F3"],
        "text_color_disabled": ["#96969F", "#777881"],
    },
    "CTkComboBox": {
        "corner_radius": 8,
        "border_width": 1,
        "fg_color": ["#FFFFFF", "#1B1B1E"],
        "border_color": list(SURFACE_BORDER),
        "button_color": ["#E1E1E6", "#3A3B43"],
        "button_hover_color": ["#D3D3DA", "#4A4B54"],
        "text_color": ["#25262C", "#F1F1F3"],
        "text_color_disabled": ["#8B8C95", "#777881"],
    },
    "CTkScrollbar": {
        "button_color": ["#B6B6BF", "#5B5C65"],
        "button_hover_color": ["#9697A1", "#72737D"],
    },
    "CTkSegmentedButton": {
        "corner_radius": 8,
        "border_width": 1,
        "fg_color": ["#E8E8EC", "#2B2C31"],
        "selected_color": ["#E8E4F5", "#3A334A"],
        "selected_hover_color": ["#DDD6EF", "#4A405E"],
        "unselected_color": ["#E8E8EC", "#2B2C31"],
        "unselected_hover_color": ["#DCDCE2", "#373840"],
        "text_color": ["#383840", "#F1F1F3"],
        "text_color_disabled": ["#8B8C95", "#777881"],
    },
    "CTkTextbox": {
        "corner_radius": 8,
        "border_width": 1,
        "fg_color": ["#FFFFFF", "#1B1B1E"],
        "border_color": list(SURFACE_BORDER),
        "text_color": ["#25262C", "#F1F1F3"],
        "scrollbar_button_color": ["#B6B6BF", "#5B5C65"],
        "scrollbar_button_hover_color": ["#9697A1", "#72737D"],
    },
    "CTkScrollableFrame": {
        "label_fg_color": ["#F0F0F2", "#29292D"],
    },
    "DropdownMenu": {
        "fg_color": ["#FFFFFF", "#222225"],
        "hover_color": ["#F0EEF5", "#303038"],
        "text_color": ["#25262C", "#F1F1F3"],
    },
    "CTkFont": {
        "macOS": {"family": "SF Pro Text", "size": 13, "weight": "normal"},
        "Windows": {"family": "Segoe UI", "size": 13, "weight": "normal"},
        "Linux": {"family": "Noto Sans CJK SC", "size": 13, "weight": "normal"},
    },
}


def apply_theme() -> None:
    """Apply the product palette without changing widget geometry or behavior."""
    # A focused dark workspace is the default; the settings tab can switch to
    # light mode and persist that choice for the next launch.
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    for widget_name, values in _THEME_OVERRIDES.items():
        ThemeManager.theme[widget_name].update(values)
