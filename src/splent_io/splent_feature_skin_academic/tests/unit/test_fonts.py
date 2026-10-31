"""The skin's faces: its own build serves them, and no other site does.

font_url names the skin's "fonts" entry, which theme draws with
feature_style, and the entry's stylesheet points at the woff2 files of the
@fontsource packages frontend/package.json pins, never at an address.
"""

import json
import re
from pathlib import Path

from splent_io.splent_feature_skin_academic import ACADEMIC_TOKENS

FEATURE = Path(__file__).resolve().parents[2]
ROOT = FEATURE.parents[2]


def _package():
    return json.loads((ROOT / "frontend" / "package.json").read_text())


def _stylesheet():
    return (FEATURE / "assets" / "css" / "fonts.css").read_text()


def test_the_skin_serves_its_own_faces():
    assert ACADEMIC_TOKENS["font_url"] == "skin_academic:fonts"
    assert _package()["splent"]["entries"] == {"fonts": "./js/fonts.js"}


def test_every_face_is_a_file_of_a_pinned_package():
    pinned = _package()["dependencies"]
    assert all(re.fullmatch(r"\d+\.\d+\.\d+", v) for v in pinned.values())
    sources = re.findall(r'url\("([^"]+)"\)', _stylesheet())
    assert sources
    for source in sources:
        assert "/".join(source.split("/")[:2]) in pinned, source
        assert source.endswith(".woff2"), source


def test_every_family_the_tokens_name_is_served():
    css = _stylesheet()
    for token in ("font_body", "font_heading", "font_display"):
        family = re.match(r"'([^']+)'", ACADEMIC_TOKENS[token]).group(1)
        assert f"font-family: '{family}';" in css, token
