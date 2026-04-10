# Numerical Methods Calculator App

A Python desktop application for solving equations using common numerical methods, with a Tkinter GUI and optional method plotting.

## Features

- GUI-based root solving workflow
- Supports multiple numerical methods
- Step-by-step iteration display
- Optional plotting for each method
- Improved equation parsing (supports expressions like `2x`, `x^2`, `sin(x)`, `ln(x)`, `x(x+1)`)

## Implemented Methods

- Bisection
- False Position
- Secant
- Newton-Raphson
- Simple Fixed-Point Iteration

## Requirements

- Python 3.8+
- Dependencies in [requirements.txt](requirements.txt)

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Usage

1. Select a method from the dropdown.
2. Enter a function in terms of `x`.
3. Enter method parameters (`a`, `b`, tolerance, max iterations).
4. Click Calculate.
5. Review root, error, and iteration details.

### Example Expressions

- `x^2 - 4`
- `2x + 1`
- `sin(x) - 0.5`
- `ln(x) + x`
- `x(x + 1)`

## Project Structure

- [main.py](main.py): App entry point
- [gui.py](gui.py): Tkinter interface
- [calculations.py](calculations.py): Input parsing and method dispatch
- [methods](methods): Numerical method implementations
- [plot_methods](plot_methods): Plotting helpers

## License

MIT License. See [LICENSE](LICENSE).
