"""Wooden orchard apple-cider market cart with bushel crates and striped canopy."""
import sand3d as s3d

OAK = ("oak", "#754E2E")
PINE = ("pine", "#A87B48")
APPLE_RED = ("plastic", "#C82E26")
APPLE_GREEN = ("plastic", "#6EB838")
CANOPY_RED = ("fabric", "#B84824")
CANOPY_CREAM = ("fabric", "#E8DCC4")
IRON = ("steel", "#34383E")

WIDTH = 1100
DEPTH = 1650
HEIGHT = 1850


def build():
    parts = []
    # 4 large spoked wooden wheels at z=0 (d=360, centers at z=180)
    with s3d.facets(10):
        for side, wx in [("left", -480), ("right", 480)]:
            for end, wy in [("rear", -520), ("front", 520)]:
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{side}_{end}", 360, 48), *OAK),
                    x=wx,
                    y=wy,
                    z=180,
                    rx=90,
                )
                parts.append(wheel)

    # Main oak cart bed (z=240..620)
    bed = s3d.at(s3d.material(s3d.box("cart_bed", 920, 1320, 380), *OAK), z=240)
    parts.append(bed)

    # Pulling handles at -Y front
    for side, hx in [("left", -320), ("right", 320)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"pull_handle_{side}", 44, 340, 44), *OAK),
            x=hx,
            y=-780,
            z=520,
        )
        parts.append(handle)

    # Sloped pine bushel crates brimming with red & green apples
    for side, cx in [("left", -230), ("right", 230)]:
        crate = s3d.at(s3d.material(s3d.box(f"bushel_crate_{side}", 400, 480, 260), *PINE), x=cx, y=-180, z=620)
        parts.append(crate)
        with s3d.facets(6):
            for ax, ox in enumerate([-100, 0, 100]):
                for ay, oy in enumerate([-120, 0, 120]):
                    mat = APPLE_RED if (ax + ay) % 2 == 0 else APPLE_GREEN
                    apple = s3d.at(
                        s3d.material(s3d.sphere(f"apple_{side}_{ax}_{ay}", 96), *mat),
                        x=cx + ox,
                        y=-180 + oy,
                        z=860,
                    )
                    parts.append(apple)

    # Striped fabric canopy on 4 corner posts reaching z=1850
    for sx in [-420, 420]:
        for sy in [-540, 540]:
            post = s3d.at(
                s3d.material(s3d.box(f"canopy_post_{sx}_{sy}", 44, 44, 1240), *OAK),
                x=sx,
                y=sy,
                z=620,
            )
            parts.append(post)

    for i in range(6):
        stripe = s3d.at(
            s3d.material(s3d.box(f"canopy_stripe_{i}", 180, 1460, 36), *(CANOPY_RED if i % 2 == 0 else CANOPY_CREAM)),
            x=-450 + i * 180,
            z=1814,
        )
        parts.append(stripe)

    return s3d.assembly("sd_harvest_cart_apple_orchard_stand", *parts)
