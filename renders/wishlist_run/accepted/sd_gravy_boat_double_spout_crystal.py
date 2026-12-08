"""Cut-crystal double-spout sauce boat with chrome foot and twin handles."""
import sand3d as s3d

GLASS = ("glass", "#E2F0F4")
CHROME = ("chrome", "#C8D0D6")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_foot", 100, 12), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("footed_stem", 48, 24, d2=76), *CHROME), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boat_body", 100, 76), *GLASS), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boat_rim", 108, 12), *GLASS), z=112))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_left", 24, 48), *GLASS), x=-62, z=92, ry=-35))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_right", 24, 48), *GLASS), x=62, z=92, ry=35))
        parts.append(s3d.at(s3d.material(s3d.box("handle_left", 12, 12, 60), *CHROME), x=-72, z=56))
        parts.append(s3d.at(s3d.material(s3d.box("handle_right", 12, 12, 60), *CHROME), x=72, z=56))
    return s3d.assembly("sd_gravy_boat_double_spout_crystal", *parts)
