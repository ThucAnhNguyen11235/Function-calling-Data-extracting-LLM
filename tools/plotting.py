from matplotlib import pyplot as plt

def plot_line(x: list[float], y: list[float]):
    """Plot x/y points."""
    plt.plot(x, y)
    plt.show()
    return {"status": "plotted", "points": len(x)}
PLOT_TOOL = {
  "type": "function",
  "function": {
    "name": "plot_line",
    "description": "Plot x/y points using matplotlib.",
    "parameters": {
      "type": "object",
      "properties": {
        "x": {"type": "array", "items": {"type": "number"}},
        "y": {"type": "array", "items": {"type": "number"}}
      },
      "required": ["x", "y"]
    }
  }
}