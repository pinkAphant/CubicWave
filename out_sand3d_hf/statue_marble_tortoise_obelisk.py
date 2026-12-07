"""Monumental marble tortoise carrying a tapered miniature obelisk on its domed shell."""
import sand3d as s3d

CONCRETE = ("concrete", "#8E9296")
MARBLE = ("marble", "#F2EFE9")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Low rectangular concrete base (1260 x 1620 x 260 at z=0..260)
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", 1260, 1620, 260), *CONCRETE), z=0))

    # 4 sturdy pillar legs (z=256..680)
    with s3d.facets(8):
        for sx in (-380, 380):
            for sy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tortoise_leg_{sx}_{sy}", 260, 424), *MARBLE), x=sx, y=sy, z=256))

        # Broad blunt-faceted octagonal marble carapace dome (z=520..1120)
        s0 = s3d.at(s3d.ellipse(1060, 1240), z=520)
        s1 = s3d.at(s3d.ellipse(1120, 1300), z=680)
        s2 = s3d.at(s3d.ellipse(760, 880), z=980)
        s3 = s3d.at(s3d.ellipse(480, 540), z=1120)
        parts.append(s3d.material(s3d.loft("tortoise_shell", s0, s1, s2, s3), *MARBLE))

        # Extended faceted head protruding forward (+Y, within +-810 mm = 1620 mm)
        h0 = s3d.at(s3d.ellipse(260, 260), y=400, z=640)
        h1 = s3d.at(s3d.ellipse(220, 220), y=560, z=740)
        h2 = s3d.at(s3d.ellipse(260, 280), y=670, z=780)
        parts.append(s3d.material(s3d.loft("tortoise_head", h0, h1, h2), *MARBLE))

        # Saddle collar atop shell (z=1040..1180)
        parts.append(s3d.at(s3d.material(s3d.cylinder("saddle_collar", 480, 140), *MARBLE), z=1040))

    # Tapered marble stele (z=1160..2480) + brass pyramidion cap (z=2480..2680)
    with s3d.facets(4):
        stele = s3d.material(s3d.cone("obelisk_stele", 420, 1320, d2=240), *MARBLE)
        cap = s3d.material(s3d.cone("obelisk_brass_cap", 240, 200, d2=0), *BRASS)
        parts.append(s3d.at(stele, z=1160, rz=45))
        parts.append(s3d.at(cap, z=2480, rz=45))

    return s3d.assembly("statue_marble_tortoise_obelisk", *parts)
