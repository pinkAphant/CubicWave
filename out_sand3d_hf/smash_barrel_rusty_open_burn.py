"""smash_barrel_rusty_open_burn: open-top rusted street burn barrel at z=0 (590x590x890mm).

Lidless hollowed rusted steel drum shell (wall 24mm, open top cavity z=260..884, facets(12)) punched around the lower rim with 8 rectangular draft air holes at z=120, filled at z=256..420 with a bed of dark ash, charred pine scrap sticks, and glowing orange ember wedges.
"""
import math

import sand3d as s3d

RUST = ("steel", "#6E4A33")
RUST_DARK = ("painted_metal", "#4E3524")
ASH = ("rock", "#2A2622")
CHAR = ("pine", "#2E2019")
EMBER = ("light", "#FF7A2A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barrel_rusty_open_burn",
    "mass_kg": {"smash_barrel_rusty_open_burn": 18.0},
    "root_extras": {"propRole": "smashable_barrel", "socketType": "prop", "contactDots": []},
}

STICKS = (
    ("stick_a", -60, 30, 380, 14, 10),
    ("stick_b", 70, -40, 380, -12, 16),
    ("stick_c", 10, 80, 380, 10, -14),
    ("stick_d", -20, -90, 380, -16, -8),
)
EMBERS = (
    ("ember_a", 40, 40, 412, 20),
    ("ember_b", -70, -30, 412, -35),
    ("ember_c", 0, -70, 412, 70),
)


def build():
    with s3d.facets(12):
        body = s3d.cylinder("burn_drum_shell", 566, 878)
        s3d.at(body, z=6)
        cavity = s3d.cylinder("cavity_cutter", 518, 634)
        s3d.at(cavity, z=260)
        body = s3d.cut(body, cavity)
        for i in range(8):
            ang = math.radians(i * 45)
            hole = s3d.box(f"draft_hole_cutter_{i}", 90, 50, 40)
            s3d.at(hole, x=271 * math.cos(ang), y=271 * math.sin(ang), z=100, rz=i * 45)
            body = s3d.cut(body, hole)
        body = s3d.material(body, *RUST)

        chime_bot = s3d.material(s3d.cylinder("chime_bottom", 590, 24), *RUST_DARK)
        s3d.at(chime_bot, z=0)
        rim_top = s3d.material(s3d.tube("rim_top_open", 590, 520, 24), *RUST_DARK)
        s3d.at(rim_top, z=866)

        ash = s3d.material(s3d.cylinder("ash_bed", 512, 164), *ASH)
        s3d.at(ash, z=256)

    parts = [body, chime_bot, rim_top, ash]
    for name, x, y, z0, rx, ry in STICKS:
        stick = s3d.material(s3d.box(name, 30, 30, 240), *CHAR)
        s3d.at(stick, x=x, y=y, z=z0, rx=rx, ry=ry)
        parts.append(stick)
    for name, x, y, z0, rz in EMBERS:
        ember = s3d.material(s3d.wedge(name, 50, 44, 26), *EMBER)
        s3d.at(ember, x=x, y=y, z=z0, rz=rz)
        parts.append(ember)

    return s3d.assembly("smash_barrel_rusty_open_burn", *parts)
