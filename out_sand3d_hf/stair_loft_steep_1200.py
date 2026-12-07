"""Steep space-saving cabin/attic timber ship-ladder stair at z=0 (1000x2100x3000 mm): twin 50x300 mm sloped pine (#c3955d) stringers (55-degree pitch), 12 separate 45 mm thick oak (#a87b48) treads (250 mm rise x 165 mm going) with alternating step-notches, and twin tubular steel (#393e45) side grab-rails on posts.
"""
import sand3d as s3d

RUN, RISE, WIDTH = 2100, 3000, 1000
GOING, TREAD_T, N_TREADS = 165, 45, 12
PINE = ("pine", "#c3955d")
OAK = ("oak", "#a87b48")
STEEL = ("steel", "#393e45")

# Stringer side profile in (x_run, z_height): parallelogram with vertical end cuts.
STRINGER = [(0, 0), (0, 300), (RUN, RISE), (RUN, RISE - 300)]


def build():
    parts = []
    # Twin sloped stringers: outer faces at y=+-500, extrusion thickness 50.
    for tag, y1 in (("left", -450), ("right", 500)):
        st = s3d.at(s3d.extrude(f"stringer_{tag}", s3d.poly(STRINGER), 50), rx=90, y=y1)
        parts.append(s3d.material(st, *PINE))

    # 12 oak treads, 250 rise x 165 going, 45 thick, spanning between stringers.
    for k in range(N_TREADS):
        z0 = (k + 1) * 250 - TREAD_T
        tread = s3d.at(s3d.box(f"tread_{k:02d}", 250, 920, TREAD_T), x=k * GOING + 133, z=z0)
        # Alternating anti-slip step notches cut at the front corners.
        if k % 2 == 0:
            tread = s3d.cut(tread, s3d.at(s3d.box(f"notch_l_{k:02d}", 60, 60, TREAD_T + 20), x=k * GOING + 38, y=-430, z=z0 - 10))
        else:
            tread = s3d.cut(tread, s3d.at(s3d.box(f"notch_r_{k:02d}", 60, 60, TREAD_T + 20), x=k * GOING + 38, y=430, z=z0 - 10))
        parts.append(s3d.material(tread, *OAK))

    # Twin tubular steel grab-rails parallel to the slope, on three posts each.
    with s3d.facets(10):
        for tag, y in (("left", -475), ("right", 475)):
            rail = s3d.wire(f"grab_rail_{tag}", [(100, y, 1229), (1462, y, 2980)], 32)
            parts.append(s3d.material(rail, *STEEL))
            for i, (px, z_base, z_top) in enumerate(((300, 490, 1506), (800, 1240, 2149), (1300, 1990, 2792))):
                post = s3d.at(s3d.cylinder(f"rail_post_{tag}_{i}", 25, z_top - z_base), x=px, y=y, z=z_base)
                parts.append(s3d.material(post, *STEEL))

    return s3d.assembly("stair_loft_steep_1200", *parts)
