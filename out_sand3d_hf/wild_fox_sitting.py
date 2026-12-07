"""Alert seated red fox with bushy tail curled neatly across its paws at z=0."""
import sand3d as s3d

ORANGE = ("leather", "#C95424")
WHITE = ("fabric", "#F4F0E8")
BLACK = ("velvet", "#1F2227")
EYE_BLK = ("glossy_plastic", "#141618")


def build():
    parts = []
    # Tucked rust-orange haunches & upright torso loft (z = 0..390)
    with s3d.facets(8):
        b_secs = [
            s3d.at(s3d.ellipse(210, 220), y=-80, z=0),
            s3d.at(s3d.ellipse(220, 240), y=-60, z=120),
            s3d.at(s3d.ellipse(170, 170), y=-10, z=250),
            s3d.at(s3d.ellipse(120, 120), y=30, z=380),
        ]
        parts.append(s3d.material(s3d.loft("fox_body", *b_secs), *ORANGE))

    # Straight black-socked front legs/paws resting on z=0
    with s3d.facets(6):
        for side, sx in (("left", -52), ("right", 52)):
            paw = s3d.material(s3d.cylinder(f"front_paw_{side}", 44, 50), *BLACK)
            leg = s3d.material(s3d.cylinder(f"front_leg_{side}", 40, 200), *BLACK)
            parts.append(s3d.at(paw, x=sx, y=74, z=0))
            parts.append(s3d.at(leg, x=sx, y=64, z=46))

    # Proud white-chested bib
    parts.append(s3d.at(s3d.material(s3d.box("white_chest", 104, 70, 180), *WHITE), y=62, z=180))

    # Head, tilted wedge snout, dark bead eyes, huge pointed black-tipped ears (max Z = 560)
    parts.append(s3d.at(s3d.material(s3d.box("fox_head", 112, 110, 96), *ORANGE), y=46, z=376))
    parts.append(s3d.at(s3d.material(s3d.wedge("fox_snout", 54, 84, 52, top=14), *ORANGE), y=126, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("nose_tip", 16, 14, 14), *EYE_BLK), y=166, z=386))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 14, 12, 14), *EYE_BLK), x=-32, y=102, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 14, 12, 14), *EYE_BLK), x=32, y=102, z=430))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_left", 44, 32, 92, top=0), *BLACK), x=-38, y=30, z=468))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_right", 44, 32, 92, top=0), *BLACK), x=38, y=30, z=468))

    # Thick faceted orange-and-white tail swooping around right side onto z=0 (X=-110..+210, Y=-240..+320)
    with s3d.facets(6):
        t_secs = [
            s3d.at(s3d.circle(90), x=0, y=-160, z=50),
            s3d.at(s3d.circle(110), x=120, y=-180, z=48),
            s3d.at(s3d.circle(110), x=145, y=20, z=46),
            s3d.at(s3d.circle(96), x=80, y=200, z=42),
        ]
        parts.append(s3d.material(s3d.loft("fox_tail", *t_secs), *ORANGE))
        parts.append(s3d.at(s3d.material(s3d.cone("tail_white_tip", 88, 120, d2=16), *WHITE), x=60, y=212, z=44, rx=-90))

    return s3d.assembly("wild_fox_sitting", *parts)
