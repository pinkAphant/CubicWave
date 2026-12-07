"""skate_bank_3x3 — 3000 x 3000 x 1500 C12 Street Bank Ramp (half-storey wedge).

Smooth 200 mm apron kick at the toe (y in [-1500, -1100]), straight 32-degree
street bank rising from z = 200 (y = -1100) to z = 1500 (y = +900), and a 600 mm
rear deck (y in [900, 1500]) with galvanized steel coping and crimson/slate
granite hubba side cheek trim.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 1500
SLAB_H = 200
Y_TOE = -1100
Y_LIP = 900

CONCRETE = ("concrete", "#d8d4c8")
SLATE = ("concrete", "#2b3038")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["cheek_trim_l", "cheek_trim_r"],
    "roles": {
        "bank_body": "skate_bank",
        "coping_bar": "grind_coping",
        "cheek_trim_l": "trim",
        "cheek_trim_r": "trim",
    },
}


def build():
    pts = [
        (0, -D / 2),
        (0, D / 2),
        (H, D / 2),
        (H, Y_LIP),
        (SLAB_H + 80, Y_TOE + 260),
        (SLAB_H, Y_TOE),
        (SLAB_H, -D / 2),
    ]
    body = s3d.at(s3d.extrude("bank_body", s3d.poly(pts), W), ry=-90, x=W / 2)
    body = s3d.material(body, *CONCRETE)
    body = s3d.cut(
        body,
        s3d.at(s3d.box("g_apron", W + 40, 24, 10), y=-1300, z=SLAB_H - 8),
        s3d.at(s3d.box("g_deck", W + 40, 24, 10), y=1200, z=H - 8),
    )

    cheek_l = s3d.material(
        s3d.at(s3d.box("cheek_trim_l", 36, 560, 1100), x=-W / 2 + 22, y=1200, z=300),
        *SLATE)
    cheek_r = s3d.material(
        s3d.at(s3d.box("cheek_trim_r", 36, 560, 1100), x=W / 2 - 22, y=1200, z=300),
        *SLATE)

    coping = s3d.material(
        s3d.at(s3d.extrude("coping_bar", s3d.polygon(12, 60), W - 8),
               ry=90, x=-(W - 8) / 2, y=Y_LIP - 6, z=H - 30),
        *COPING)

    return s3d.assembly("skate_bank_3x3", body, coping, cheek_l, cheek_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_bank_3x3.glb")
