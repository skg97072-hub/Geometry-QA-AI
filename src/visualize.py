import matplotlib.pyplot as plt

def plot_base(geometries):
    for g in geometries:
        x, y = g.xy
        plt.plot(x, y, color="lightgray", linewidth=1)
    plt.axis("equal")

def highlight_error(geometry, point):
    x, y = geometry.xy
    plt.plot(x, y, linewidth=2)
    plt.scatter(point[0], point[1], s=80)
