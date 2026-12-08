"""Seven felt bats and six orange yarn pom-poms on dark twine."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1400, 35, 180
TWINE = ("oak", "#1e2226")
BLACK = ("velvet", "#181a1e")
ORANGE = ("velvet", "#f97316")


def build():
    parts = []
    with s3d.facets(4):
        parts.append(s3d.material(s3d.wire("dark_twine_cord", [(-700, 0, 165), (-460, 0, 155), (-230, 0, 165), (0, 0, 155), (230, 0, 165), (460, 0, 155), (700, 0, 165)], 10), *TWINE))
        bat_profile = s3d.poly([(-90, 60), (-45, 140), (-15, 110), (0, 180), (15, 110), (45, 140), (90, 60), (35, 65), (0, 0), (-35, 65)])
        for i in range(7):
            x = -600 + i * 200
            bat = s3d.at(s3d.material(s3d.extrude(f"die_cut_felt_bat_{i}", bat_profile, 12), *BLACK), x=x, y=-5, z=0, rx=90)
            parts.append(bat)
        for i in range(6):
            x = -500 + i * 200
            parts.append(s3d.at(s3d.material(s3d.sphere(f"orange_yarn_pom_pom_{i}", 34), *ORANGE), x=x, z=123))
    return s3d.assembly("hallow_bat_garland_felt", *parts)
