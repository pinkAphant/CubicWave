"""station_outdoor_ice_merchandiser — 1480x880x1680 mm outdoor bagged-ice freezer chest.

Seated at z=0: painted_metal (#eae8e0) insulated box with a painted_metal (#2e5896)
ICE header band, twin slanted chrome (#cfd6dc) doors on door_l_hinge / door_r_hinge
revolute joints, and a compressor grille (s3d.facets(8)).
"""
import sand3d as s3d

CREAM = ("painted_metal", "#eae8e0")
BLUE = ("painted_metal", "#2e5896")
CHROME = ("chrome", "#cfd6dc")
DARK = ("painted_metal", "#2a2e33")

W, D, H = 1480, 880, 1680


def build():
    parts = []
    # insulated box: base plinth, hollowed body, top lid
    plinth = s3d.at(s3d.material(s3d.box("freezer_plinth", W, D, 120), *DARK), z=0)
    body = s3d.at(s3d.material(s3d.box("freezer_body", W, D, 1380), *CREAM), z=120)
    body = s3d.shell(body, 40, open="+Z")
    lid = s3d.at(s3d.material(s3d.box("freezer_lid", W, D, 180), *CREAM), z=1500)
    parts += [plinth, body, lid]

    # ICE header band across the front
    band = s3d.at(s3d.material(s3d.box("ice_header_band", W - 80, 30, 220), *BLUE),
                  y=-(D // 2 + 15), z=1240)
    parts.append(band)

    # twin slanted chrome doors on the front face
    for sx, name, jname in ((-1, "door_l", "door_l_hinge"), (1, "door_r", "door_r_hinge")):
        door = s3d.at(s3d.material(s3d.box(name, 660, 40, 1180), *CHROME),
                      x=sx * 340, y=-(D // 2 + 20), z=160)
        s3d.joint(jname, door, on=s3d.bbox(body, "-X-Y-Z" if sx < 0 else "+X-Y-Z"),
                   kind="revolute", axis="-Z" if sx < 0 else "+Z", range=(0, 100))
        parts.append(door)

    # compressor grille: recessed dark panel + 8-facet vent bars
    grille = s3d.at(s3d.material(s3d.box("compressor_grille", 520, 20, 300), *DARK),
                    y=-(D // 2 + 10), z=220)
    parts.append(grille)
    with s3d.facets(8):
        for i in range(4):
            vent = s3d.at(s3d.material(s3d.cylinder(f"grille_vent_{i}", 24, 480), *CHROME),
                          x=-240, y=-(D // 2 + 24), z=260 + i * 70, ry=90)
            parts.append(vent)
    return s3d.assembly("station_outdoor_ice_merchandiser", *parts)
