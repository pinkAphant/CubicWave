"""Karamja domed wooden-slat lobster pot with funnel mouth (760x520x460mm)."""
import sand3d as s3d

FRAME_MAT = ('oak', '#8A6238')
ROPE_MAT = ('fabric', '#C2AA7E')
ACCENT_MAT = ('rock', '#5E6268')


def build():
    parts = []
    # Weighted flat slatted base seated at z=0
    for i, sy in enumerate((-210, -105, 0, 105, 210)):
        slat = s3d.at(s3d.box("base_slat_%d" % i, 760, 48, 28), y=sy, z=0)
        parts.append(s3d.material(slat, *FRAME_MAT))
    # Arched wooden hoops and top runner slats
    with s3d.facets(16):
        for i, hx in enumerate((-330, -150, 150, 330)):
            hoop_raw = s3d.at(s3d.torus("pot_hoop_%d" % i, 480, 26), x=hx, z=220, ry=90)
            cut_b = s3d.at(s3d.box("hoop_cut_%d" % i, 120, 600, 260), x=hx, z=-260)
            parts.append(s3d.material(s3d.cut(hoop_raw, cut_b), *FRAME_MAT))
        funnel = s3d.at(s3d.cone("entry_funnel", 220, 180, 90), x=140, z=210, ry=-90)
        parts.append(s3d.material(funnel, *ROPE_MAT))
    for i, (sy, sz) in enumerate(((-200, 150), (-140, 320), (0, 420), (140, 320), (200, 150))):
        rib = s3d.at(s3d.box("top_rib_%d" % i, 760, 28, 22), y=sy, z=sz)
        parts.append(s3d.material(rib, *FRAME_MAT))
    ballast = s3d.at(s3d.chamfer(s3d.box("ballast_stone", 160, 120, 64), 16), x=-180, z=28)
    parts.append(s3d.material(ballast, *ACCENT_MAT))
    return s3d.assembly("fishing_lobster_pot", *parts)
