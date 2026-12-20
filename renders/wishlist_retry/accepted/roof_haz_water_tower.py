"""Industrial gray and safety-yellow elevated rooftop wooden-stave water tower."""
import sand3d as s3d

GRAY = ("steel", "#727880")
YELLOW = ("painted_metal", "#E5B822")
WOOD = ("oak", "#7A5230")


def build():
    parts = []
    with s3d.facets(8):
        # Four braced steel legs at z=0..1500
        for i, (lx, ly) in enumerate([(-480, -480), (480, -480), (-480, 480), (480, 480)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 80, 80, 1500), *GRAY), x=lx, y=ly, z=0))

        # Cross braces
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 960, 40, 40), *GRAY), y=-480, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 960, 40, 40), *GRAY), y=480, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 40, 960, 40), *GRAY), x=-480, z=700))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 40, 960, 40), *GRAY), x=480, z=700))

        # Platform deck at z=1500..1540
        parts.append(s3d.at(s3d.material(s3d.box("platform", 1400, 1400, 40), *GRAY), z=1500))

        # Octagonal wooden-stave tank at z=1540..2040
        tank = s3d.at(s3d.material(s3d.cylinder("stave_tank", 1100, 500), *WOOD), z=1540)
        band_bot = s3d.at(s3d.material(s3d.cylinder("band_bot", 1140, 40), *GRAY), z=1580)
        band_top = s3d.at(s3d.material(s3d.cylinder("band_top", 1140, 40), *GRAY), z=1960)
        parts.extend([tank, band_bot, band_top])

        # Safety-yellow conical cap at z=2040..2400
        cap = s3d.at(s3d.material(s3d.cone("roof_cap", 1240, 360, d2=60), *YELLOW), z=2040)
        parts.append(cap)

    return s3d.assembly("roof_haz_water_tower", *parts)
