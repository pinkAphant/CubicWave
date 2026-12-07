"""Sleek blunt-faceted red fox trotting stealthily at z=0 (260x1020x480mm)."""
import sand3d as s3d

ORANGE = ("leather", "#C95424")
WHITE = ("fabric", "#F4F0E8")
BLACK = ("velvet", "#1F2227")
EYE_BLK = ("glossy_plastic", "#141618")


def build():
    parts = []
    # Four slim black-velvet-socked tapered legs stepped cleanly at z=0
    with s3d.facets(6):
        leg_specs = [(-56, -150, -10), (56, -130, 12), (-56, 150, 12), (56, 130, -10)]
        for idx, (lx, ly, ang) in enumerate(leg_specs, 1):
            sock = s3d.material(s3d.cylinder(f"leg_sock_{idx}", 38, 100), *BLACK)
            upper = s3d.material(s3d.cone(f"leg_upper_{idx}", 40, 120, d2=60), *ORANGE)
            parts.append(s3d.at(sock, x=lx, y=ly, z=0))
            parts.append(s3d.at(upper, x=lx, y=ly, z=96, rx=ang))

    # Lean burnt-orange body (y=-190..+190, z=180..310) + hip bulge (width = 260)
    parts.append(s3d.at(s3d.material(s3d.box("fox_body", 160, 380, 130), *ORANGE), y=0, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("hip_bulge", 260, 120, 110), *ORANGE), y=-100, z=188))

    # Crisp white bib chest
    parts.append(s3d.at(s3d.material(s3d.box("white_bib", 104, 80, 100), *WHITE), y=170, z=190))

    # Diamond head, long narrow wedge muzzle, nose tip, tall black-backed ears (max Z = 480)
    parts.append(s3d.at(s3d.material(s3d.box("fox_head", 120, 114, 96), *ORANGE), y=230, z=290))
    parts.append(s3d.at(s3d.material(s3d.wedge("fox_muzzle", 52, 92, 50, top=14), *ORANGE), y=320, z=296))
    parts.append(s3d.at(s3d.material(s3d.box("nose_tip", 18, 14, 14), *EYE_BLK), y=364, z=304))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 14, 12, 14), *EYE_BLK), x=-34, y=288, z=346))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 14, 12, 14), *EYE_BLK), x=34, y=288, z=346))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_left", 44, 32, 96, top=0), *BLACK), x=-40, y=220, z=384))
    parts.append(s3d.at(s3d.material(s3d.wedge("ear_right", 44, 32, 96, top=0), *BLACK), x=40, y=220, z=384))

    # Oversized straight-streaming bushy orange tail ending in bright white tip cone (Y=-650..+370 = 1020 mm)
    parts.append(s3d.at(s3d.material(s3d.box("fox_tail", 110, 350, 104), *ORANGE), y=-350, z=192))
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("tail_white_tip", 104, 180, d2=12), *WHITE), y=-470, z=192, rx=90))

    return s3d.assembly("wild_fox_trotting", *parts)
