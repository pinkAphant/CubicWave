"""Timber chalet rotisserie kiosk with twin spits and pretzel sign."""
import sand3d as s3d

WIDTH = 1650
DEPTH = 920
HEIGHT = 2350
PINE = ("pine", "#b88f58")
DARK_PINE = ("walnut", "#65452b")
GLASS = ("glass", "#e2f4f8")
STEEL = ("brushed_steel", "#aeb9c2")
CHICKEN = ("oak", "#c98b43")
PRETZEL = ("oak", "#70472a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "timber_body",
    "mass_kg": {"timber_body": 145.0},
    "root_extras": {"propRole": "rotisserie_chicken_booth", "socketType": "food_stand", "contactDots": []},
}


def build():
    parts = []
    body = s3d.box("timber_body", WIDTH, DEPTH, 900)
    body = s3d.cut(body, s3d.at(s3d.box("oven_window_cut", 1120, 220, 420), y=-420, z=300))
    parts.append(s3d.at(s3d.material(body, *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("oven_window", 1100, 20, 400), *GLASS), y=-450, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("oven_hearth", 1180, 260, 40), *DARK_PINE), y=-300, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("counter", WIDTH, 260, 60), *DARK_PINE), y=-330, z=900))
    for x in (-720, 720):
        for y in (-360, 360):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{x}_{y}", 90, 90, 1450), *DARK_PINE), x=x, y=y, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("roof_eave", WIDTH, DEPTH, 80), *DARK_PINE), z=2270))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", WIDTH, DEPTH, 120), *PINE), z=2230))
    for i, x in enumerate((-300, 300)):
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spit_{i}", 24, 760), *STEEL), x=x, y=-120, z=1120, rx=90))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"chicken_{i}", 180), *CHICKEN), x=x, y=-120, z=1030))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("pretzel_sign", 300, 55), *PRETZEL), y=-480, z=1900, rx=90))
    return s3d.assembly("wf_euro_rotisserie_chicken_booth", *parts)
