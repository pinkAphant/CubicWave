"""Towable carnival popcorn trailer with gullwing hatch and striped canopy."""
import sand3d as s3d

RED = ("painted_metal", "#E84838")
CREAM = ("painted_metal", "#F4EAD5")
TEAL = ("painted_metal", "#2A7B78")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#D8EFF6")
BRASS = ("brass", "#D8A84E")

WIDTH = 2450
DEPTH = 1550
HEIGHT = 2350


def build():
    parts = []
    # Pneumatic wheels seated at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_wheel_{sx}", 420, 120), *RUBBER),
                x=sx * (WIDTH // 2 - 60),
                z=210,
                ry=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_hub_{sx}", 180, 140), *BRASS),
                x=sx * (WIDTH // 2 - 50),
                z=210,
                ry=90,
            )
            parts.extend([wheel, hub])

    # Tongue jack seated at z=0
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 120, 420, 80), *STEEL), y=-DEPTH // 2 + 210, z=220)
    jack = s3d.at(s3d.material(s3d.box("tongue_jack", 80, 80, 260), *STEEL), y=-DEPTH // 2 + 120, z=0)
    parts.extend([tongue, jack])

    # Trailer chassis & lower body
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", WIDTH - 240, DEPTH - 120, 120), *STEEL), z=240)
    body = s3d.at(s3d.material(s3d.box("trailer_body", WIDTH - 200, DEPTH - 160, 780), *RED), z=360)
    counter = s3d.at(s3d.material(s3d.box("serving_counter", WIDTH - 120, 260, 44), *CREAM), y=-DEPTH // 2 + 140, z=1140)
    parts.extend([chassis, body, counter])

    # Interior popcorn warmer & gullwing hatch
    warmer = s3d.at(s3d.material(s3d.box("popcorn_warmer", 520, 420, 480), *BRASS), x=-520, y=120, z=1140)
    hatch = s3d.at(s3d.material(s3d.box("gullwing_hatch", WIDTH - 320, 40, 420), *TEAL), y=-DEPTH // 2 + 100, z=1560, rx=-24)
    parts.extend([warmer, hatch])

    # Striped canopy roof & awning posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"awning_post_{sx}_{sy}", 48, 48, 1180), *STEEL),
                x=sx * (WIDTH // 2 - 220),
                y=sy * (DEPTH // 2 - 220),
                z=1140,
            )
            parts.append(post)

    roof = s3d.at(s3d.material(s3d.box("canopy_roof", WIDTH - 100, DEPTH - 100, 120), *CREAM), z=2230)
    roof_trim = s3d.at(s3d.material(s3d.box("canopy_trim", WIDTH - 60, DEPTH - 60, 40), *RED), z=2190)
    parts.extend([roof, roof_trim])

    return s3d.assembly("ev_popcorn_wagon_trailer_snack_stand", *parts)
