"""Jeweled Faberge-style hinged trinket egg on brass stand."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
COBALT = ("ceramic", "#2563EB")
CRYSTAL = ("glass", "#E0F2FE")


def build():
    parts = []
    with s3d.facets(8):
        # Brass tripod cradle at z=0
        for i, (cx, cy) in enumerate([(-28, -16), (28, -16), (0, 28)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cradle_foot_{i}", 18, 14), *BRASS), x=cx, y=cy, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cradle_cup", 56, 22), *BRASS), z=14))

        # Enameled cobalt lower egg body (hollowed)
        lower_egg = s3d.at(s3d.material(s3d.sphere("cobalt_egg_lower", 92), *COBALT), z=28)
        lower_cut = s3d.at(s3d.cylinder("lower_egg_cut", 96, 40), z=74)
        lower_egg = s3d.cut(lower_egg, lower_cut)
        parts.append(lower_egg)

        # Crystal equatorial band
        parts.append(s3d.at(s3d.material(s3d.cylinder("crystal_band", 94, 12), *CRYSTAL), z=74))

        # Hinged upper egg lid + crystal finial
        upper_egg = s3d.at(s3d.material(s3d.sphere("cobalt_egg_upper", 92), *COBALT), z=86)
        upper_cut = s3d.at(s3d.box("upper_egg_cut", 120, 120, 60), z=26)
        upper_egg = s3d.cut(upper_egg, upper_cut)
        finial = s3d.at(s3d.material(s3d.cone("crystal_finial", 24, 24, d2=8), *CRYSTAL), z=121)
        lid_grp = s3d.group("egg_lid_group", upper_egg, finial)
        parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(lower_egg, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("easter_porcelain_egg_box_faberge", *parts)
