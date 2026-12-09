"""Rust C12 emerald skin tool cupboard seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#343A40")
PAPER = ("plastic", "#E8E2CE")

W, D, H = 500, 800, 1450


def build():
    parts = []
    # Four corner feet (z=0..40)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{i}", 60, 60, 40), *STEEL), x=sx * (W / 2 - 40), y=sy * (D / 2 - 40), z=0))
    # Hollowed cupboard body (z=40..1350)
    body = s3d.at(s3d.material(s3d.box("cupboard_body", W, D, 1310), *EMERALD), z=40)
    cavity = s3d.at(s3d.box("cavity", W - 60, D - 60, 1250), z=70)
    parts.append(s3d.cut(body, cavity))
    # Interior shelves
    for i, z in enumerate((450, 850)):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", W - 60, D - 60, 20), *EMERALD), z=z))
    # Twin doors with brass handles (front -Y)
    for i, sx in enumerate((-1, 1)):
        door = s3d.at(s3d.material(s3d.box(f"door_{i}", W / 2 - 10, 24, 1240), *EMERALD), x=sx * (W / 4 - 5), y=-(D / 2 - 12), z=75)
        handle = s3d.at(s3d.material(s3d.box(f"handle_{i}", 20, 30, 120), *BRASS), x=sx * 40, y=-(D / 2 - 24), z=700)
        parts += [door, handle]
    # Padlock latch
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 60, 30, 80), *BRASS), y=-(D / 2 - 15), z=680))
    # Side blueprint cubby with rolled paper
    cubby = s3d.at(s3d.material(s3d.box("blueprint_cubby", 120, 200, 300), *EMERALD), x=W / 2 + 60, z=900)
    parts.append(cubby)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blueprint_roll", 60, 260), *PAPER), x=W / 2 + 60, z=1200))
    return s3d.assembly("c12_emerald_tool_cupboard", *parts)
