"""Tavern Banquet Table & Roast Platter 1840x880x960 mm seated at z=0: heavy oak trestle table with brass platter, roast, bread, and tankards."""
import sand3d as s3d

OAK = ("oak", "#684428")
BRASS = ("brass", "#D8A84E")
ROAST = ("bark", "#6E3B1E")
BREAD = ("oak", "#C88E42")
TANKARD = ("steel", "#9AA0A6")


def build():
    parts = []
    # Four chunky trestle legs (60x60x700)
    for sx in (-820, 820):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"trestle_leg_{sx}_{sy}", 60, 60, 700), *OAK), x=sx, y=sy, z=0))
    # Cross stretcher beam
    parts.append(s3d.at(s3d.material(s3d.box("stretcher_beam", 1640, 60, 60), *OAK), y=0, z=220))
    # Thick oak tabletop (1840 x 880 x 60 at z=700..760)
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", 1840, 880, 60), *OAK), z=700))

    with s3d.facets(8):
        # Brass platter + roasted meat joint + bread loaves
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_platter", 420, 24), *BRASS), x=-240, y=0, z=760))
        parts.append(s3d.at(s3d.material(s3d.sphere("roast_joint", 240), *ROAST), x=-240, y=0, z=784))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bread_loaf_1", 110, 220), *BREAD), x=260, y=-120, z=760, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bread_loaf_2", 110, 220), *BREAD), x=260, y=120, z=760, ry=90))
        # Two tankards (z=760..960)
        parts.append(s3d.at(s3d.material(s3d.cylinder("tankard_1", 110, 200), *TANKARD), x=680, y=-220, z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tankard_2", 110, 200), *TANKARD), x=680, y=220, z=760))

    return s3d.assembly("tavern_feast_table_roast", *parts)
