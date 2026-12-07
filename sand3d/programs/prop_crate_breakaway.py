"""prop_crate_breakaway: 600 x 600 x 600 mm separate-board wooden loot crate.

Six grouped panels contain 24 independently named planks, battens and diagonal
braces, plus four separate corner posts: no solid cube and no boolean union. The
click-clack gadget idiom supplies a dynamic compound root and breakImpulseNs;
crashEffect=shatter_planks lets the consumer burst the preserved board meshes.
There are deliberately no fake hinges or interactivity toggles on this prop.
"""
import sand3d as s3d

W, D, H = 600, 600, 600

PINE = ("pine", "#B98245")
PINE_LIGHT = ("pine", "#CC9955")
PINE_DARK = ("oak", "#81552E")
BRACE = ("oak", "#6E4527")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 18.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "crate_breakaway",
        "socketType": "floor",
        "breakImpulseNs": 32.0,
        "crashEffect": "shatter_planks",
        "contactDots": [],
    },
}


def _box(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    """One separate, placed and explicitly dressed board or brace."""
    part = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)
    return s3d.material(part, *mat)


def _floor_panel(name, z, top=False):
    """Three real slats; the top adds two raised cross battens."""
    parts = []
    for i, y in enumerate((-172, 0, 172)):
        root_name = "body" if name == "bottom_panel" and i == 0 else f"{name}_slat_{i}"
        parts.append(_box(root_name, 504, 164, 16 if top else 32,
                          PINE_LIGHT if i == 1 else PINE, y=y, z=z))
    if top:
        for side, x in (("l", -160), ("r", 160)):
            parts.append(_box(f"top_batten_{side}", 64, 504, 16,
                              BRACE, x=x, z=584))
    return s3d.group(name, *parts)


def _broad_panel(name, y, diagonal_sign):
    """Three horizontal boards and one diagonal, all independent meshes."""
    parts = []
    for i, z in enumerate((56, 226, 396)):
        parts.append(_box(f"{name}_slat_{i}", 504, 28, 148,
                          PINE_LIGHT if i == 1 else PINE, y=y, z=z))
    if y < 0:
        parts.append(_box("front_diagonal", 56, 12, 560, BRACE,
                          x=-198, y=-294, z=66, ry=45))
    else:
        parts.append(_box("back_diagonal", 56, 12, 560, BRACE,
                          x=198, y=294, z=66, ry=-45))
    return s3d.group(name, *parts)


def _side_panel(name, x, mirror=False):
    """Three side boards and a diagonal in the Y/Z plane."""
    parts = []
    for i, z in enumerate((56, 226, 396)):
        parts.append(_box(f"{name}_slat_{i}", 28, 504, 148,
                          PINE_DARK if i == 1 else PINE, x=x, z=z))
    if mirror:
        parts.append(_box("right_diagonal", 12, 56, 560, BRACE,
                          x=294, y=-198, z=66, rx=-45))
    else:
        parts.append(_box("left_diagonal", 12, 56, 560, BRACE,
                          x=-294, y=198, z=66, rx=45))
    return s3d.group(name, *parts)


def build():
    panels = [
        _floor_panel("bottom_panel", 0),
        _broad_panel("front_panel", -274, -1),
        _broad_panel("back_panel", 274, 1),
        _side_panel("left_panel", -274),
        _side_panel("right_panel", 274, mirror=True),
        _floor_panel("top_panel", 568, top=True),
    ]
    posts = []
    for x, xs in ((-276, "l"), (276, "r")):
        for y, ys in ((-276, "f"), (276, "b")):
            posts.append(_box(f"corner_post_{xs}{ys}", 48, 48, 600,
                              PINE_DARK, x=x, y=y))
    panels.append(s3d.group("corner_posts", *posts))
    return s3d.assembly("prop_crate_breakaway", *panels)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_crate_breakaway.glb")
