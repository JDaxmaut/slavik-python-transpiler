# Slavik — Russian Language Python Transpiler

![Python](https://img.shields.io/badge/python-3.6+-blue.svg)
![Status](https://img.shields.io/badge/status-draft-yellow.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

Transpiles Russian-keyword code into executable Python. Write Python using Russian syntax!

## Examples

```python
молвити("Привет, мир!")
# → print("Привет, мир!")

аще истина:
    молвити("Да!")
# → if True:
#     print("Да!")

доколе кривда:
    молвити("Бесконечность")
# → while False:
#     print("Бесконечность")
```

## How it works

`slavik.py` reads a `.slavik` file, replaces Russian keywords with Python equivalents via regex, and outputs a `.py` file.

### Keyword mappings

| Russian | Python |
|---------|--------|
| `молвити` | `print` |
| `аще` | `if` |
| `покону` | `for` |
| `доколе` | `while` |
| `дѣиство` | `def` |
| `воротити` | `return` |
| `борзо` | `import` |
| `чтеши` | `input` |
| `истина` | `True` |
| `кривда` | `False` |
| `ничтоже` | `None` |

## Usage

```bash
python slavik.py program.slavik
python translated.py  # run the transpiled output
```

## Files

- `slavik.py` — the transpiler
- `test.py` — example program in Russian syntax
- `translated.py` — the transpiled output (also runnable)