import matplotlib.colors


def set_lightness(color, lightness):
    rgb = matplotlib.colors.to_rgb(color)
    hsv = matplotlib.colors.rgb_to_hsv(rgb)
    hsv[-1] = hsv[-1] * lightness
    rgb = matplotlib.colors.hsv_to_rgb(hsv)
    return rgb


def cmap_transparent(color, name=None, **kwargs):
    r, g, b = matplotlib.colors.to_rgb(color)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        name if name else f"{color}_transparent",
        [(r, g, b, 0.0), (r, g, b, 1.0)],
        **kwargs,
    )
    return cmap
