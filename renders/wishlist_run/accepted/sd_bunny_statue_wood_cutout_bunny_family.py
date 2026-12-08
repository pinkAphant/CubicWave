"""sd_bunny_statue_wood_cutout_bunny_family — 860x240x820 mm trio of painted wooden lawn bunnies.

`pine` (#7D5432) ground stake bar holding three silhouetted `painted_metal` (#F4F0E8),
`painted_metal` (#F4B8Pink), and `painted_metal` (#A8DCF4) rabbits with fluffy `fabric`
(#FFFFFF) pom-pom tails.
"""
import sand3d as s3d

PINE = ("pine", "#7D5432")
WHITE = ("painted_metal", "#F4F0E8")
PINK = ("painted_metal", "#F4B8CC")
BLUE = ("painted_metal", "#A8DCF4")
FLUFF = ("fabric", "#FFFFFF")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "bunny_family_body",
    "mass_kg": {"bunny_family_body": 18.0},
    "root_extras": {"propRole": "lawn_bunny_family", "socketType": "ground", "contactDots": []},
}


def bunny(name, mat, x, z, w, h, t):
    """Flat silhouetted bunny plaque: body, head, two ears, pom-pom tail."""
    body = s3d.at(s3d.box(f"{name}_body", w, t, int(h * 0.55)), x=x, z=z)
    head = s3d.at(s3d.box(f"{name}_head", int(w * 0.62), t, int(h * 0.3)), x=x, z=z + int(h * 0.55))
    ear_w = max(12, int(w * 0.14))
    ear_h = int(h * 0.32)
    ear_l = s3d.at(s3d.box(f"{name}_ear_l", ear_w, t, ear_h), x=x - int(w * 0.18), z=z + int(h * 0.85) - ear_h)
    ear_r = s3d.at(s3d.box(f"{name}_ear_r", ear_w, t, ear_h), x=x + int(w * 0.18), z=z + int(h * 0.85) - ear_h)
    tail = s3d.at(s3d.box(f"{name}_tail", 40, t + 16, 40), x=x + int(w * 0.42), z=z + int(h * 0.12))
    return s3d.group(f"{name}_group", body, head, ear_l, ear_r, tail)


def build():
    bar = s3d.at(s3d.material(s3d.box("bunny_family_body", 860, 60, 40), *PINE), z=0)
    b1 = s3d.material(bunny("bunny_white", WHITE, -280, 40, 220, 560, 24), *WHITE)
    b2 = s3d.material(bunny("bunny_pink", PINK, 0, 40, 240, 620, 24), *PINK)
    b3 = s3d.material(bunny("bunny_blue", BLUE, 280, 40, 220, 560, 24), *BLUE)
    tails = []
    for i, (x, h) in enumerate(((-280, 560), (0, 620), (280, 560))):
        t = s3d.at(s3d.material(s3d.box(f"pom_tail_{i}", 44, 44, 44), *FLUFF), x=x + 100, y=0, z=40 + int(h * 0.12))
        tails.append(t)
    return s3d.assembly("sd_bunny_statue_wood_cutout_bunny_family", bar, b1, b2, b3, *tails)
