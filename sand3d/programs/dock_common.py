"""Shared construction for WO-C12-014 rectangular pile-dock modules.

All dimensions are authored millimetres, Z-up. A complete water module is 3000
mm from bed to deck top; recipes place its bed at -2000 mm relative to water,
so the deck top is +800 mm and two metres of every pile remain submerged.
"""
import math

import sand3d as s3d

TIMBER = ("pine", "#745538")
WET_TIMBER = ("walnut", "#3f352d")
STEEL = ("brushed_steel", "#7f8c91")
RUBBER = ("rubber", "#202528")
ROPE = ("fabric", "#b49a6a")


def _join(parts):
    return s3d.join(parts[0], *parts[1:])


def _brace(name, start, end, width=110):
    """A rectangular brace centred between two arbitrary YZ/XZ endpoints."""
    dx, dy, dz = (end[i] - start[i] for i in range(3))
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    centre = tuple((start[i] + end[i]) / 2 for i in range(3))
    if abs(dx) > abs(dy):
        ob = s3d.box(name, length, width, width)
        return s3d.at(ob, *centre, ry=-math.degrees(math.atan2(dz, dx)), anchor="center")
    ob = s3d.box(name, width, length, width)
    return s3d.at(ob, *centre, rx=math.degrees(math.atan2(dz, dy)), anchor="center")


def foundation(name, width, depth):
    """Four and only four structural corner piles, each with its own bed foot."""
    parts = []
    corners = []
    for sx, xname in ((-1, "w"), (1, "e")):
        for sy, yname in ((-1, "s"), (1, "n")):
            tag = f"{yname}{xname}"
            x, y = sx * (width / 2 - 180), sy * (depth / 2 - 180)
            corners.append((tag, x, y))
            pad = s3d.material(s3d.at(s3d.extrude(f"bed_foot_{tag}", s3d.polygon(12, 360), 120), x=x, y=y), *STEEL)
            screw = s3d.material(s3d.at(s3d.extrude(f"foot_screw_{tag}", s3d.polygon(12, 120), 300), x=x, y=y, z=120), *STEEL)
            # These four pile_* objects are the complete structural pile set.
            pile = s3d.material(s3d.at(s3d.extrude(f"pile_{tag}", s3d.polygon(12, 280), 2500), x=x, y=y, z=300), *WET_TIMBER)
            cap = s3d.material(s3d.at(s3d.box(f"pile_cap_{tag}", 360, 360, 80), x=x, y=y, z=2720), *STEEL)
            parts.extend((pad, screw, pile, cap))

    # Underwater X bracing on both long sides; each visible brace gets a hull collider.
    for sx, side in ((-1, "west"), (1, "east")):
        x = sx * (width / 2 - 180)
        y0, y1 = -(depth / 2 - 180), depth / 2 - 180
        parts.append(s3d.material(_brace(f"brace_{side}_a", (x, y0, 650), (x, y1, 2250)), *STEEL))
        parts.append(s3d.material(_brace(f"brace_{side}_b", (x, y0, 2250), (x, y1, 650)), *STEEL))
    # Transverse headstock ties leave the central water volume open.
    for sy, side in ((-1, "south"), (1, "north")):
        parts.append(s3d.material(s3d.at(s3d.box(f"headstock_{side}", width - 360, 140, 180), y=sy * (depth / 2 - 180), z=2500), *WET_TIMBER))
    return s3d.assembly(name, *parts)


def deck(name, width, depth, bumper_end=False):
    """A flush 200 mm deck: 120 mm frame plus 80 mm replaceable planks."""
    parts = []
    for sx, side in ((-1, "west"), (1, "east")):
        parts.append(s3d.material(s3d.at(s3d.box(f"stringer_{side}", 160, depth, 120), x=sx * (width / 2 - 240)), *WET_TIMBER))
    for sy, side in ((-1, "south"), (1, "north")):
        parts.append(s3d.material(s3d.at(s3d.box(f"rim_{side}", width, 140, 120), y=sy * (depth / 2 - 70)), *WET_TIMBER))
    count = max(3, round(depth / 250))
    pitch = depth / count
    for i in range(count):
        parts.append(s3d.material(s3d.at(s3d.box(f"deck_plank_{i:02d}", width, pitch - 12, 80), y=-depth / 2 + pitch * (i + 0.5), z=120), *TIMBER))
    if bumper_end:
        parts.append(s3d.material(s3d.at(s3d.box("end_bumper", width - 300, 180, 220), y=depth / 2 - 90, z=80), *RUBBER))
    return s3d.assembly(name, *parts)


def complete_bay(name, width, depth, bumper_end=False):
    """A bounded complete four-pile bay, not a monolithic marina."""
    base = foundation(f"{name}_foundation", width, depth)
    top = deck(f"{name}_deck", width, depth, bumper_end)
    s3d.at(top, z=2800)
    return s3d.assembly(name, base, top)


def cleat(name="dock_cleat"):
    base = s3d.material(s3d.box("cleat_base", 260, 140, 40), *STEEL)
    stem = s3d.material(s3d.at(s3d.box("cleat_stem", 70, 70, 120), z=40), *STEEL)
    horns = s3d.material(s3d.at(s3d.box("cleat_horns", 420, 70, 60), z=130), *STEEL)
    return s3d.assembly(name, base, stem, horns)


def bumper(name="dock_bumper"):
    body = s3d.material(s3d.box("bumper_body", 240, 180, 800), *RUBBER)
    bands = [s3d.material(s3d.at(s3d.box(f"bumper_band_{i}", 260, 200, 50), z=z), *STEEL) for i, z in enumerate((120, 610))]
    return s3d.assembly(name, body, *bands)


def ladder(name="dock_ladder"):
    parts = []
    for sx, side in ((-1, "left"), (1, "right")):
        parts.append(s3d.material(s3d.at(s3d.box(f"ladder_rail_{side}", 70, 90, 2400), x=sx * 300), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"ladder_hook_{side}", 70, 420, 70), x=sx * 300, y=-165, z=2330), *STEEL))
    for i in range(8):
        parts.append(s3d.material(s3d.at(s3d.box(f"ladder_rung_{i}", 600, 80, 55), z=180 + i * 275), *STEEL))
    return s3d.assembly(name, *parts)
