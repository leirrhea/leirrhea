#!/usr/bin/env python3
"""Checks the profile README: local assets, anchors, table icons and listed projects."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


class ProfileReadmeTests(unittest.TestCase):
    def setUp(self):
        self.text = README.read_text(encoding="utf-8")

    def test_relative_links_and_images_exist(self):
        targets = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)", self.text)
        self.assertTrue(targets)
        for target in targets:
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            self.assertTrue((ROOT / target).exists(), "missing local link asset: %s" % target)

    def test_table_icons_are_markdown_and_local(self):
        self.assertNotIn("<img", self.text)
        for asset in ("assets/open-mpc-catalog.png", "assets/baglama-plus.png",
                      "assets/virtual-controller.png", "assets/crossfader.png",
                      "assets/usb-audio.png", "assets/control-map.png", "assets/dupetrack.png"):
            self.assertIn("](assets/" + asset.split("/", 1)[1] + ")", self.text, asset)

    def test_header_badges_and_quick_links(self):
        for part in ("label=latest%20release", "MPC%20OS%203.11%2B", "MPC%20add--in", "license-MIT",
                     "actions/workflow/status/leirrhea/leirrhea/ci.yml",
                     "Latest download", "Open MPC Catalog"):
            self.assertIn(part, self.text, part)

    def test_all_public_projects_listed(self):
        for repo in ("mpc-vst-banglama", "mpc-virtual-controller", "mpc-crossfader",
                     "mpc-usb-audio", "mpc-control-map", "mpc-lua-scripts"):
            self.assertIn("github.com/leirrhea/" + repo, self.text, repo)
        self.assertIn("https://leirrhea.github.io/mpc-crossfader/", self.text)

    def test_local_anchors_resolve(self):
        headings = re.findall(r"^#{1,6}\s+(.+?)\s*$", self.text, re.M)
        slugs = set()
        for h in headings:
            s = h.lower()
            s = re.sub(r"[^\w\s-]", "", s).strip()
            s = s.replace(" ", "-")
            slugs.add(s)
        for anchor in re.findall(r"\]\(#([^)]+)\)", self.text):
            self.assertIn(anchor, slugs, "anchor #%s" % anchor)


if __name__ == "__main__":
    unittest.main()
