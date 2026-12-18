"""2480x6400x1980 mm lakeside pontoon party boat seated at z=0: twin aluminium pontoons, pine deck, blue fabric Bimini canopy, perimeter rails, helm console."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
PINE = ("pine", "#A67848")
FABRIC = ("fabric", "#385888")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pontoon_{sx}", 520, 5800), *ALU),
                                x=sx * 980, y=0, z=260, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 2480, 6400, 120), *PINE), y=0, z=400))
    # perimeter rails
    for sx in (-1, 1):
        for y in (-2900, -1500, 0, 1500, 2900):
            parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{sx}_{y}", 40, 40, 420), *ALU),
                                x=sx * 1200, y=y, z=520))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_top_{sx}", 40, 5800, 40), *ALU),
                            x=sx * 1200, y=0, z=920))
    # Bimini canopy on four posts
    for sx in (-1, 1):
        for y in (-1200, 1200):
            parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{sx}_{y}", 50, 50, 1400), *ALU),
                                x=sx * 1000, y=y, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("bimini_canopy", 2200, 2800, 60), *FABRIC), y=0, z=1920))
    # helm console with wheel
    parts.append(s3d.at(s3d.material(s3d.box("helm_console", 500, 400, 700), *PINE), x=0, y=-2600, z=520))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("steering_wheel", 300, 30), *FABRIC),
                            x=0, y=-2380, z=1020, rx=90))
    return s3d.assembly("marine_party_pontoon_boat", *parts)
