# Scientific Calculator

A small desktop scientific calculator written in Python with `tkinter`. It is a single file, has no third-party dependencies, and runs on Windows, macOS and Linux.

## Features

- Basic arithmetic: `+  -  *  /  ^` (power) and `%` (remainder)
- Scientific functions: `sqrt`, `sin`, `cos`, `tan`, `log` (base 10), `ln` (natural log)
- Constants: `pi` and `e`
- Brackets and implicit multiplication: `2pi`, `3(4+1)`, `2sin(0)` and `(1+2)(3)` all work
- Clean results: `0.1+0.2` shows `0.3`, and `4.0` shows `4`
- Clear error messages instead of crashes (see [Errors](#errors))
- Use the on-screen buttons, your keyboard, or both
- Safe evaluation: only the listed functions and constants are allowed

## Requirements

- Python 3.8 or newer
- `tkinter` (included with the standard Python installers for Windows and macOS)

On Debian/Ubuntu Linux, install it with:

```bash
sudo apt install python3-tk
```

## Run

```bash
python calculator.py
```

Use `python3 calculator.py` if `python` points to Python 2 on your system.

## Buttons

| Button | What it does |
| --- | --- |
| `0-9`, `.` | Enter numbers |
| `+  -  *  /` | Add, subtract, multiply, divide |
| `^` | Power (`2^10` = 1024) |
| `%` | Remainder (`10%3` = 1) |
| `(`  `)` | Brackets |
| `sqrt(` | Square root |
| `sin(`  `cos(`  `tan(` | Trigonometry, angles in **radians** |
| `log(` | Logarithm, base 10 |
| `ln(` | Natural logarithm |
| `pi`, `e` | The constants π and e |
| `DEL` | Delete the character before the cursor |
| `C` | Clear the display |
| `=` | Calculate |

Buttons insert text at the cursor, so you can click inside the display and edit the middle of an expression.

## Keyboard

| Key | Action |
| --- | --- |
| `Enter` | Calculate |
| `Esc` | Clear |
| Any other key | Type directly into the display |

You can also type `×` and `÷` in place of `*` and `/`.

## Examples

| You enter | Result |
| --- | --- |
| `12+3` | `15` |
| `2^10` | `1024` |
| `sqrt(16)` | `4` |
| `sin(pi/2)` | `1` |
| `log(1000)` | `3` |
| `ln(e)` | `1` |
| `2pi` | `6.283185307` |
| `3(4+1)` | `15` |
| `0.1+0.2` | `0.3` |

Results are shown with up to 10 significant digits. Very large results appear in scientific notation, for example `1e+20`.

## Errors

| Message | Cause |
| --- | --- |
| Cannot divide by zero | For example `1/0` |
| Math error (e.g. sqrt of a negative) | For example `sqrt(-1)` or `ln(0)` |
| Number is too large | The result overflows |
| Invalid expression | Incomplete or unsupported input, such as `2+` or `(2` |

The message appears above the display and clears when you press the next key.

## Customize

Everything lives in `calculator.py`:

- **Button layout:** edit the `BUTTONS` list. Each inner list is one row of five buttons.
- **Add a function:** add it to the `NAMES` dictionary, for example `"abs": abs`, then add a matching button such as `"abs("` to `BUTTONS`. Implicit multiplication in `calculate()` only knows the built-in function names, so a new name also needs adding to the `re.sub` pattern if you want `2abs(3)` to work.
- **Degrees instead of radians:** wrap the trig functions in `NAMES`, for example `"sin": lambda x: math.sin(math.radians(x))`.
- **Colors and fonts:** change the color constants and `FONT` at the top of the file, and the button colors where the buttons are created.

## Limitations

- Trigonometric functions use radians.
- Expressions are evaluated with Python's `eval` restricted to the whitelisted names, so huge chained powers such as `9^9^9` can make the app freeze while Python computes them.
- Scientific notation typed by hand (for example `1e5`) is not guaranteed to work, because `e` is also the constant.
