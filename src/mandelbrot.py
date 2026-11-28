"""Draw the Mandelbrot set in the terminal and save it as mandelbrot.png.

Exercise 1: make this script run with `uv run mandelbrot.py`.
Do not change the code, only use `uv add`.
"""

import numpy as np
import yaml
import
from PIL import Image
from rich.console import Console
from rich.text import Text

# Change the settings and run the script again.
# Try: center: [-0.7436, 0.1318], zoom: 300, max_iterations: 500
SETTINGS = """
center: [-0.75, 0.0]
zoom: 1
max_iterations: 80
terminal_width: 80
image_width: 1200
"""


def mandelbrot(width, height, center, zoom, max_iterations):
    """Count for each pixel how many steps it takes to leave the set."""
    x_span = 3.0 / zoom
    y_span = x_span * height / width
    x = np.linspace(center[0] - x_span / 2, center[0] + x_span / 2, width)
    y = np.linspace(center[1] + y_span / 2, center[1] - y_span / 2, height)
    c = x[np.newaxis, :] + 1j * y[:, np.newaxis]

    z = np.zeros_like(c)
    steps = np.full(c.shape, max_iterations)
    for i in range(max_iterations):
        inside = steps == max_iterations
        z[inside] = z[inside] ** 2 + c[inside]
        steps[inside & (np.abs(z) > 2)] = i + 1
    return steps


def colorize(steps, max_iterations):
    """Turn step counts into RGB colors (points inside the set are black)."""
    t = np.sqrt(steps / max_iterations)
    red = 9 * (1 - t) * t**3
    green = 15 * (1 - t) ** 2 * t**2
    blue = 8.5 * (1 - t) ** 3 * t
    rgb = np.stack([red, green, blue], axis=-1)
    return (rgb * 255).clip(0, 255).astype(np.uint8)


def rich_color(pixel):
    return f"rgb({pixel[0]},{pixel[1]},{pixel[2]})"


def show_in_terminal(console, rgb):
    """Draw two pixels per character: the top one as text, the bottom one as background."""
    text = Text()
    for top_row, bottom_row in zip(rgb[0::2], rgb[1::2]):
        for top, bottom in zip(top_row, bottom_row):
            text.append("▀", style=f"{rich_color(top)} on {rich_color(bottom)}")
        text.append("\n")
    console.print(text, end="")


def main():
    settings = yaml.safe_load(SETTINGS)
    center = settings["center"]
    zoom = settings["zoom"]
    max_iterations = settings["max_iterations"]
    console = Console()

    width = min(settings["terminal_width"], console.width)
    steps = mandelbrot(width, width * 4 // 5 // 2 * 2, center, zoom, max_iterations)
    show_in_terminal(console, colorize(steps, max_iterations))

    width = settings["image_width"]
    steps = mandelbrot(width, width * 4 // 5, center, zoom, max_iterations)
    Image.fromarray(colorize(steps, max_iterations)).save("mandelbrot.png")
    console.print(
        f"[bold green]Saved mandelbrot.png[/] ({width} x {width * 4 // 5} pixels)"
    )


if __name__ == "__main__":
    main()
