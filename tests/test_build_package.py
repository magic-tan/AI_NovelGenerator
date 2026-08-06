from pathlib import Path
import subprocess
import unittest
from unittest import mock

from scripts import build_package


class BuildPackageTest(unittest.TestCase):
    def test_deep_merge_preserves_existing_nested_plist_values(self):
        target = {
            "CFBundleName": "Novel Generator",
            "CFBundleIcons": {"Primary": {"Legacy": True}},
        }
        source = {
            "CFBundleIcons": {"Primary": {"Modern": True}},
            "CFBundleIconName": "NovelGenerator",
        }

        build_package.deep_merge(target, source)

        self.assertEqual(target["CFBundleName"], "Novel Generator")
        self.assertEqual(
            target["CFBundleIcons"]["Primary"],
            {"Legacy": True, "Modern": True},
        )
        self.assertEqual(target["CFBundleIconName"], "NovelGenerator")

    @mock.patch.object(build_package, "find_actool", return_value=False)
    def test_required_modern_icon_fails_without_xcode(self, _find_actool):
        with self.assertRaisesRegex(RuntimeError, "Xcode 26 is required"):
            build_package.compile_modern_macos_icon(Path("unused.app"), required=True)

    @mock.patch.object(build_package, "run")
    def test_signing_failure_prevents_dmg_creation(self, run):
        run.side_effect = [
            None,
            None,
            subprocess.CalledProcessError(1, ["codesign"]),
        ]

        with self.assertRaises(subprocess.CalledProcessError):
            build_package.create_signed_macos_dmg(
                Path("Novel Generator.app"),
                Path("NovelGenerator-macOS.dmg"),
            )

        self.assertEqual(run.call_count, 3)


if __name__ == "__main__":
    unittest.main()
