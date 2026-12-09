"""Push-button electric painted_metal herb mill with glass dome and chrome blade cup."""
import sand3d as s3d

METAL = ("painted_metal", "#282C32")
GLASS = ("glass", "#D8EEF4")
CHROME = ("chrome", "#C0C8D0")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("mill_base", 72, 48), z=0)
        cup = s3d.at(s3d.cylinder("chrome_blade_cup", 56, 24), z=48)
        dome = s3d.at(s3d.dome("glass_viewing_dome", 64, 76), z=72)
    parts = [s3d.material(base, *METAL), s3d.material(cup, *CHROME), s3d.material(dome, *GLASS)]
    return s3d.assembly("grinder_electric_mill", *parts)
