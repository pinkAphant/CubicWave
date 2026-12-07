"""C12 3000x6000x1920 mm kinked flat-down-flat concrete hubba & 7-step skate stair seated at z=0: 1800 mm wide 7-step stair flight (z=200..1500) paired on -X with a multi-kinked flat-down-flat hubba ledge (z=1920 down to z=620) armored with red steel coping bars."""
import sand3d as s3d

W, D = 3000, 6000
BASE_H = 200
RISE = 186
GOING = 700
STAIR_W = 1800
STAIR_X = 600   # stair flight x -300..1500
LEDGE_W = 1000
LEDGE_X = -1000  # hubba x -1500..-500
TOP_Z = 1880
BOT_Z = 620
CONC = ("concrete", "#d4d0c5")
RED = ("painted_metal", "#cc382b")


def build():
    slab = s3d.material(s3d.box("hubba7_base_slab", W, D, BASE_H), *CONC)
    parts = [slab]
    # 7-step stair flight as one poured solid (profile z relative to slab top), rising toward +Y
    pts = [(-1900, 0), (3000, 0), (3000, 7 * RISE)]
    for i in range(7):
        y_edge = 3000 - GOING * (i + 1)
        z_top = 7 * RISE - RISE * i
        pts.append((y_edge, z_top))
        if i < 6:
            pts.append((y_edge, z_top - RISE))
    stair = s3d.material(s3d.extrude("stair_flight", s3d.poly(pts), STAIR_W), *CONC)
    stair = s3d.at(stair, rx=90, rz=90, x=STAIR_X - STAIR_W / 2, z=BASE_H)
    parts.append(stair)
    # kinked flat-down-flat hubba ledge as one poured solid (profile z relative to slab top)
    hubba = s3d.material(s3d.extrude("hubba_ledge", s3d.poly([
        (-3000, 0), (3000, 0), (3000, TOP_Z - BASE_H), (1800, TOP_Z - BASE_H),
        (-600, BOT_Z - BASE_H), (-3000, BOT_Z - BASE_H),
    ]), LEDGE_W), *CONC)
    hubba = s3d.at(hubba, rx=90, rz=90, x=LEDGE_X - LEDGE_W / 2, y=0, z=BASE_H)
    parts.append(hubba)
    # red round coping bar following the whole kinked ledge crest
    with s3d.facets(10):
        coping = s3d.material(s3d.wire("hubba_coping", [
            (LEDGE_X, 2980, TOP_Z + 20),
            (LEDGE_X, 1800, TOP_Z + 20),
            (LEDGE_X, -600, BOT_Z + 20),
            (LEDGE_X, -2980, BOT_Z + 20),
        ], 40), *RED)
    parts.append(coping)
    return s3d.assembly("c12_skate_hubba_kinked_3x6", *parts)
