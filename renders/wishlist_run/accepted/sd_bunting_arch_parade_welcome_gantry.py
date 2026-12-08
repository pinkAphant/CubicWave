"""July 4th street parade bunting arch with fluted columns and star banner."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
BLUE = ("painted_metal", "#2452B8")
YELLOW = ("painted_metal", "#FFE048")
RED = ("fabric", "#D82228")

WIDTH = 2400
DEPTH = 380
HEIGHT = 2350


def build():
    parts = []
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            base = s3d.at(s3d.cylinder(f"column_base_{side}", 380, 120), x=sx * 1000, z=0)
            shaft = s3d.at(s3d.cylinder(f"fluted_column_{side}", 220, 1780), x=sx * 1000, z=120)
            capital = s3d.at(s3d.cylinder(f"column_capital_{side}", 320, 100), x=sx * 1000, z=1900)
            parts.extend([s3d.material(base, *PINE), s3d.material(shaft, *PINE), s3d.material(capital, *PINE)])
            for i, dx in enumerate([-60, 0, 60]):
                flute = s3d.at(s3d.cylinder(f"column_flute_{side}_{i}", 24, 1740), x=sx * 1000 + dx, y=-108, z=140)
                parts.append(s3d.material(flute, *PINE))

    header = s3d.at(s3d.box("arched_header_banner", WIDTH, 180, 300), z=2000)
    parts.append(s3d.material(header, *BLUE))
    crown = s3d.at(s3d.box("header_crown_trim", WIDTH, 220, 60), z=2290)
    parts.append(s3d.material(crown, *YELLOW))

    for i, sx in enumerate([-900, -450, 0, 450, 900]):
        star = s3d.at(s3d.box(f"banner_star_{i}", 120, 24, 120), x=sx, y=-102, z=2090)
        parts.append(s3d.material(star, *YELLOW))

    with s3d.facets(6):
        for i, sx in enumerate([-720, -240, 240, 720]):
            swag = s3d.at(s3d.sphere(f"fabric_swag_{i}", 220), x=sx, y=-110, z=1880)
            parts.append(s3d.material(swag, *RED))

    return s3d.assembly("sd_bunting_arch_parade_welcome_gantry", *parts)
