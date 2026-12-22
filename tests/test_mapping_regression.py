"""Baseline: main.py blob 3180a15b06783b12f866908245219f5546426974."""
import json
from pathlib import Path
from braillepy.main import braille_dict, char_to_braille, words_to_braille


def test_all_legacy_mappings():
    baseline = json.loads(Path(__file__).with_name("legacy_mappings.json").read_text(encoding="utf-8"))
    assert len(baseline) == 252
    assert baseline["“"] == r"\u2826"
    baseline["“"] = "⠦"
    assert braille_dict == baseline
    for key in baseline:
        expected = "".join(baseline.get(c, c) for c in key)
        assert char_to_braille(key) == expected
        assert words_to_braille(key) == expected
