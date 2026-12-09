"""Armored industrial rustbelt refrigerator with latch handle and vents."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#2A2E33")
CHROME = ("chrome", "#D0D6DC")

WIDTH = 750
DEPTH = 750
HEIGHT = 1850


def build():
    parts = []
    # Base plinth & main cabinet
    plinth = s3d.at(s3d.material(s3d.box("fridge_plinth", WIDTH, DEPTH, 80), *DARK), z=0)
    body = s3d.at(s3d.material(s3d.box("fridge_body", WIDTH, DEPTH, HEIGHT - 80), *OXIDE), z=80)
    parts.extend([plinth, body])

    # Galvanized steel side armor plates & top cap
    for sx in (-1, 1):
        armor = s3d.at(s3d.material(s3d.box(f"side_armor_{sx}", 24, DEPTH - 60, HEIGHT - 240), *GALV), x=sx * (WIDTH // 2 - 12), z=140)
        parts.append(armor)
    top_cap = s3d.at(s3d.material(s3d.box("top_cap", WIDTH + 20, DEPTH + 20, 40), *GALV), z=HEIGHT - 40)
    parts.append(top_cap)

    # Front doors: upper freezer door + lower main door
    for dz, dh, tag in ((1180, 620, "freezer"), (80, 1060, "main")):
        door = s3d.at(s3d.material(s3d.box(f"door_{tag}", WIDTH - 60, 44, dh), *GALV), y=-(DEPTH // 2 + 22), z=dz)
        handle = s3d.at(s3d.material(s3d.box(f"handle_{tag}", 36, 48, 220), *CHROME), x=WIDTH // 2 - 110, y=-(DEPTH // 2 + 60), z=dz + dh // 2 - 110)
        parts.extend([door, handle])

    # Heavy latch handle on main door
    latch = s3d.at(s3d.material(s3d.box("latch_bar", 140, 36, 48), *DARK), x=WIDTH // 2 - 110, y=-(DEPTH // 2 + 68), z=920)
    parts.append(latch)

    # Front vent grille slats
    for vz in range(160, 360, 50):
        slat = s3d.at(s3d.material(s3d.box(f"vent_slat_{vz}", 420, 16, 20), *DARK), x=-80, y=-(DEPTH // 2 + 28), z=vz)
        parts.append(slat)

    return s3d.assembly("c12_rustbelt_fridge", *parts)
