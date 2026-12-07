"""Shared exact-millimetre construction for the C12 rambler hero assets."""
import sand3d as s3d


def box(name, w, d, h, material, x=0, y=0, z=0, **kwargs):
    transforms = {k: kwargs.pop(k) for k in ("rx", "ry", "rz", "anchor") if k in kwargs}
    ob = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z, **transforms)
    return s3d.material(ob, *material, **kwargs)


def profile(name, points_yz, width, material, x=0):
    ob = s3d.at(s3d.extrude(name, s3d.poly([(z, y) for y, z in points_yz]), width),
                ry=-90, x=x + width / 2)
    return s3d.material(ob, *material)


def framed_leaf(name, w, h, material, glass=None, x=0, y=0, z=0, lites=0):
    """A 60 mm framed leaf; optional glass has real perimeter clearance."""
    parts = []
    stile = 90
    rail = 100
    for sx in (-1, 1):
        parts.append(box(f"{name}_stile", stile, 60, h, material,
                         x=x + sx * (w - stile) / 2, y=y, z=z))
    parts.append(box(f"{name}_bottom", w - 2 * stile, 60, rail, material,
                     x=x, y=y, z=z))
    parts.append(box(f"{name}_top", w - 2 * stile, 60, rail, material,
                     x=x, y=y, z=z + h - rail))
    inner_w, inner_h = w - 2 * stile, h - 2 * rail
    if glass:
        parts.append(box(f"{name}_glass", inner_w - 8, 20, inner_h - 8, glass,
                         x=x, y=y, z=z + rail + 4, opacity=0.48))
        for i in range(1, lites):
            parts.append(box(f"{name}_muntin", inner_w, 60, 40, material,
                             x=x, y=y, z=z + rail + i * inner_h / lites - 20))
    else:
        parts.append(box(f"{name}_panel", inner_w, 40, inner_h, material,
                         x=x, y=y, z=z + rail))
    return s3d.group(name, *parts)


def louvered_leaf(name, w, h, material, x=0, y=0, z=0):
    parts = [box(f"{name}_back", w, 24, h, material, x=x, y=y + 12, z=z)]
    for i in range(9):
        parts.append(box(f"{name}_louver", w - 160, 40, 70, material,
                         x=x, y=y - 10, z=z + 250 + i * 165, rx=-18))
    parts.append(box(f"{name}_knob", 45, 35, 45, ("brass", "#d8a84e"),
                     x=x + (0.32 * w if x < 0 else -0.32 * w), y=y - 38, z=z + 950))
    return s3d.group(name, *parts)


def wall_frame(prefix, w, d, h, opening_w, opening_h, side_material, trim_material):
    side = (w - opening_w) / 2
    parts = []
    for sign, tag in ((-1, "left"), (1, "right")):
        parts.append(box(f"{prefix}_{tag}_pier", side, d, h, side_material,
                         x=sign * (opening_w + side) / 2))
        parts.append(box(f"{prefix}_{tag}_casing", 70, 20, opening_h + 70, trim_material,
                         x=sign * (opening_w / 2 + 35), y=-d / 2 + 14))
    parts.append(box(f"{prefix}_lintel", opening_w, d, h - opening_h, side_material,
                     z=opening_h))
    parts.append(box(f"{prefix}_head_casing", opening_w + 140, 20, 70, trim_material,
                     y=-d / 2 + 14, z=opening_h))
    return parts
