# -*- coding: utf-8 -*-
import unittest

from ui.localization import translate_text


class LocalizationTest(unittest.TestCase):
    def test_top_level_tabs_round_trip(self):
        self.assertEqual("主要功能", translate_text("Main Functions", False))
        self.assertEqual("Main Functions", translate_text("主要功能", True))

    def test_word_count_labels_follow_language(self):
        self.assertEqual("Words: 1,234", translate_text("字数：1,234", True))
        self.assertEqual(
            "本章内容（可编辑）  字数：12",
            translate_text("Chapter content (editable)  Words: 12", False),
        )

    def test_short_step_labels_fit_fixed_button_width(self):
        self.assertEqual("1 · Architecture", translate_text("步骤1 · 生成架构", True))
        self.assertEqual("步骤1 · 生成架构", translate_text("1 · Architecture", False))
        self.assertEqual("4 · Finalize", translate_text("4 · Finalize", True))

    def test_appearance_controls_round_trip(self):
        self.assertEqual("Appearance:", translate_text("界面主题：", True))
        self.assertEqual("Light", translate_text("浅色", True))
        self.assertEqual("深色", translate_text("Dark", False))


if __name__ == "__main__":
    unittest.main()
