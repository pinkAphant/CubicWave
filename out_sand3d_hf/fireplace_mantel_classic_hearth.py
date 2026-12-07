"""Classic architectural living-room fireplace mantel surround with hearth, logs, and embers."""
import sand3d as s3d

MARBLE = ("marble", "#D9D5CC")
OAK = ("oak", "#A67B4B")
CONCRETE = ("concrete", "#2F3135")
STEEL = ("steel", "#222528")
BARK = ("bark", "#5A3E2B")
EMBER = ("light", "#FF5E1F")

W, D, H = 1640, 560, 1340


def build():
    parts = []
    # Raised chamfered marble hearth slab (1640 x 560 x 90 at z=0..90)
    hearth = s3d.extrude("marble_hearth_slab", s3d.rect(1640, 560, chamfer=12), 90)
    hearth = s3d.at(s3d.material(hearth, *MARBLE), x=0, y=0, z=0)
    parts.append(hearth)

    # Recessed dark concrete firebox surround (z=90..850) + open front (-Y)
    fb_back = s3d.at(s3d.material(s3d.box("firebox_back_wall", 952, 48, 760), *CONCRETE), x=0, y=260, z=90)
    fb_left = s3d.at(s3d.material(s3d.box("firebox_side_left", 48, 360, 760), *CONCRETE), x=-456, y=80, z=90)
    fb_right = s3d.at(s3d.material(s3d.box("firebox_side_right", 48, 360, 760), *CONCRETE), x=456, y=80, z=90)
    fb_top = s3d.at(s3d.material(s3d.box("firebox_top_lintel", 960, 360, 60), *CONCRETE), x=0, y=80, z=850)
    parts.extend([fb_back, fb_left, fb_right, fb_top])

    # Fluted oak pilaster surround legs (z=90..1200) + upper frieze
    for side, px in (("left", -600), ("right", 600)):
        pilaster = s3d.at(s3d.material(s3d.box(f"oak_pilaster_{side}", 240, 320, 1110), *OAK), x=px, y=100, z=90)
        flute = s3d.at(s3d.material(s3d.box(f"pilaster_trim_{side}", 180, 20, 980), *OAK), x=px, y=-64, z=140)
        parts.extend([pilaster, flute])

    frieze = s3d.at(s3d.material(s3d.box("oak_mantel_frieze", 960, 320, 290), *OAK), x=0, y=100, z=910)
    parts.append(frieze)

    # Stepped dentil crown mantel shelf (1640 x 380 x 140 at z=1200..1340)
    crown_sub = s3d.at(s3d.material(s3d.box("mantel_dentil_trim", 1560, 340, 60), *OAK), x=0, y=90, z=1200)
    mantel_top = s3d.at(s3d.material(s3d.box("mantel_top_shelf", 1640, 380, 80), *OAK), x=0, y=80, z=1260)
    parts.extend([crown_sub, mantel_top])

    # Black steel log grate, 3 stacked bark logs, glowing ember coals inside firebox
    grate = s3d.at(s3d.material(s3d.box("steel_log_grate", 620, 240, 42), *STEEL), x=0, y=60, z=90)
    embers = s3d.at(s3d.material(s3d.box("glowing_ember_bed", 560, 200, 32), *EMBER), x=0, y=60, z=118)
    parts.extend([grate, embers])
    with s3d.facets(8):
        for idx, (lx, lz, llen) in enumerate(((-90, 180, 520), (90, 180, 480), (0, 250, 440))):
            log = s3d.at(s3d.material(s3d.cylinder(f"bark_log_{idx+1}", 104, llen), *BARK), x=-llen // 2, y=60 + lx * 0.4, z=lz, ry=90)
            parts.append(log)

    return s3d.assembly("fireplace_mantel_classic_hearth", *parts)
