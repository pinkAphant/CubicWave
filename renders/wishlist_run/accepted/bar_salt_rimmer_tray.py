"""Three-tier swinging margarita salt-and-lime rimmer tray seated at z=0 fanned open with ceramic and foam sponge."""
import sand3d as s3d

PLASTIC = ("plastic", "#24282E")
CERAMIC = ("ceramic", "#F4F2EC")
FOAM = ("foam", "#3A3E44")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tray_base", 164, 12), *PLASTIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tray_hub", 44, 44), *PLASTIC), z=12))
        for i, (cx, cy) in enumerate([(-52, 0), (52, 0), (0, 52)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"well_{i}", 52, 18), *PLASTIC), x=cx, y=cy, z=12))
            if i == 0:
                parts.append(s3d.at(s3d.material(s3d.cylinder("salt_mound", 42, 14), *CERAMIC), x=cx, y=cy, z=26))
            elif i == 1:
                parts.append(s3d.at(s3d.material(s3d.cylinder("lime_mound", 42, 14), *FOAM), x=cx, y=cy, z=26))
            else:
                parts.append(s3d.at(s3d.material(s3d.cylinder("chili_mound", 42, 14), *CERAMIC), x=cx, y=cy, z=26))
    return s3d.assembly("bar_salt_rimmer_tray", *parts)
