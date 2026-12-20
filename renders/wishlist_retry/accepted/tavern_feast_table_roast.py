"""Tavern Banquet Table & Roast Platter 1840x880x960 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#684428")
BRASS = ("brass", "#D8A84E")
BREAD = ("oak", "#B87A3D")
ROAST = ("oak", "#7A4228")
STEEL = ("steel", "#454A52")


def build():
    parts = []
    # Heavy oak trestle table (1840 x 880 x 880)
    for sx in (-760, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_{sx}", 110, 720, 820), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stretcher", 1420, 90, 90), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1840, 880, 60), *OAK), z=820))

    # Brass platter + roasted meat joint + bread loaves + 2 tankards
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("roast_platter", 360, 24), *BRASS), x=-180, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("roast_joint", 220), *ROAST), x=-180, z=904))
        parts.append(s3d.at(s3d.material(s3d.sphere("loaf_1", 140), *BREAD), x=260, y=-140, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("loaf_2", 140), *BREAD), x=260, y=140, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tankard_1", 110, 160), *STEEL), x=-620, y=-220, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tankard_2", 110, 160), *STEEL), x=-620, y=220, z=880))

    return s3d.assembly("tavern_feast_table_roast", *parts)
