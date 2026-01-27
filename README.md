# braillepy

This is a library to convert text to braille in python using unicode. This includes all the key characters on a Standard English Keyboard.

## Installation

You can install the package using pip:

```bash
pip install braillepy
```

## Example usage

from braillepy import char_to_braille

result = char_to_braille("Hello, World!")
print(result)

from braillepy import words_to_braille
words_to_braille

result = words_to_braille("Hello, World!")
print(result)
