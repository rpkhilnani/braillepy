# BraillePy
Native Python Unicode Braille character conversion. Python 3.10+, MIT.

```bash
pip install braillepy
```

```python
from braillepy import char_to_braille, words_to_braille
print(char_to_braille("Hello, World!"))
print(words_to_braille("Hello, World!"))
```
Both functions accept keyword-only `errors` (`preserve`, `replace`, `ignore`, `strict`) and `replacement` (default U+2826). Whitespace and existing Braille cells pass through. Strict mode reports unsupported characters. Custom contractions retain legacy substring replacement behavior; strict error indices refer to the post-contraction string.

This release preserves legacy effective mappings except for the corrected opening curly quote. Numeric indicators and capitalization remain character-based. Multi-character dictionary keys are retained but not automatically matched. The default contraction dictionary is empty. This is not a validated UEB or Grade 2 translator and is not intended as certified embosser-ready output.

Run tests with `python -m pytest` after installing the development extras.
