"""Stainless-steel 3-burner propane BBQ grill with side shelves (1320x620x1180 mm)."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#C8D0D8")
DARK = ("steel", "#23262C")
CHROME = ("chrome", "#DCE2E8")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # 4 locking casters at z=0..60
    with s3d.facets(8):
        for i, (cx, cy) in enumerate(((-420, -180), (420, -180), (-420, 180), (420, 180))):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 60, 36), *RUBBER), x=cx - 18, y=cy, z=30, ry=90)
            parts.append(wheel)

    # Cart body z=60..720
    cart = s3d.at(s3d.material(s3d.box("bbq_cart", 920, 420, 660), *BRUSHED), z=60)
    parts.append(cart)

    # Cart doors (front)
    for i, dx in enumerate((-220, 220)):
        door = s3d.at(s3d.material(s3d.box(f"cart_door_{i}", 380, 20, 480), *BRUSHED), x=dx, y=-218, z=120)
        parts.append(door)
        handle = s3d.at(s3d.material(s3d.box(f"door_handle_{i}", 120, 24, 24), *CHROME), x=dx, y=-232, z=520)
        parts.append(handle)

    # Cookbox z=720..920
    cookbox = s3d.at(s3d.material(s3d.box("cookbox", 920, 420, 200), *BRUSHED), z=720)
    parts.append(cookbox)

    # Arched hood z=920..1180
    hood = s3d.at(s3d.material(s3d.box("bbq_hood", 920, 420, 180), *BRUSHED), z=920)
    hood_top = s3d.at(s3d.material(s3d.box("hood_crown", 880, 380, 80), *BRUSHED), z=1100)
    parts.extend([hood, hood_top])

    # Hood handle
    hood_handle = s3d.at(s3d.material(s3d.box("hood_handle", 320, 30, 30), *CHROME), y=-225, z=960)
    parts.append(hood_handle)

    # Side tables z=720..760
    for i, sx in enumerate((-600, 600)):
        shelf = s3d.at(s3d.material(s3d.box(f"side_table_{i}", 280, 380, 40), *DARK), x=sx, z=720)
        parts.append(shelf)

    # 4 chrome control knobs on front of cookbox
    with s3d.facets(8):
        for i in range(4):
            knob = s3d.at(s3d.material(s3d.cylinder(f"knob_{i}", 44, 30), *CHROME), x=-270 + i * 180, y=-210, z=800, rx=90)
            parts.append(knob)

    return s3d.assembly("cozy_gas_bbq_grill_3burner", *parts)
