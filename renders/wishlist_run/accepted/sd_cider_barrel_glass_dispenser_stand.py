"""Tabletop glass cider dispenser on a slatted pine crate riser."""
import sand3d as s3d

PINE = ("pine", "#8F643A")
GLASS = ("glass", "#D8ECEE")
CIDER = ("water", "#C86E1E")
BRASS = ("brass", "#C99A3B")
CINNAMON = ("bark", "#6E4226")


def build():
    parts = []
    # Slatted pine crate riser (360 x 360 x 120)
    for sx in (-170, 170):
        for sy in (-170, 170):
            parts.append(s3d.at(s3d.material(s3d.box(f"crate_post_{sx}_{sy}", 24, 24, 120), *PINE), x=sx, y=sy, z=0))
    for sy in (-170, 170):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_rail_f_{sy}", 360, 20, 24), *PINE), y=sy, z=20))
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_rail_b_{sy}", 360, 20, 24), *PINE), y=sy, z=84))
    for sx in (-170, 170):
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_rail_l_{sx}", 20, 320, 24), *PINE), x=sx, z=20))
        parts.append(s3d.at(s3d.material(s3d.box(f"crate_rail_r_{sx}", 20, 320, 24), *PINE), x=sx, z=84))
    parts.append(s3d.at(s3d.material(s3d.box("crate_top", 360, 360, 20), *PINE), z=100))

    with s3d.facets(10):
        # Clear faceted glass jar (z=120..480)
        jar = s3d.at(s3d.material(s3d.cylinder("glass_dispenser_jar", 240, 360), *GLASS), z=120)
        cider = s3d.at(s3d.material(s3d.cylinder("amber_cider_fill", 216, 280), *CIDER), z=128)
        lid = s3d.at(s3d.material(s3d.cylinder("brass_lid", 256, 24), *BRASS), z=480)
        parts.extend([jar, cider, lid])

        # Brass spigot on front (-Y)
        with s3d.facets(6):
            spigot = s3d.at(s3d.material(s3d.cylinder("brass_spigot", 24, 64), *BRASS), y=-110, z=180, rx=90)
            tap = s3d.at(s3d.material(s3d.cylinder("spigot_tap", 16, 48), *BRASS), y=-160, z=160)
            parts.extend([spigot, tap])

    # Cinnamon sticks resting on crate top
    for i, (cx, cy) in enumerate(((-140, -140), (-110, -140), (-125, -110))):
        parts.append(s3d.at(s3d.material(s3d.box(f"cinnamon_stick_{i}", 14, 14, 110), *CINNAMON), x=cx, y=cy, z=120))

    return s3d.assembly("sd_cider_barrel_glass_dispenser_stand", *parts)
