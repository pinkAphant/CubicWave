"""bathtub_alcove_1500 — 1520x760x560 mm 3-wall alcove soaking tub, apron at -Y, floor z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F5F6F7")
CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []
    # basin floor slab ties every wall together
    parts.append(s3d.material(
        s3d.at(s3d.box("basin_floor", 1520, 760, 110), z=0), *CERAMIC))
    # front apron (-Y) with a real recessed kick groove
    apron = s3d.material(
        s3d.at(s3d.box("front_apron", 1520, 90, 450), z=110, y=-335), *CERAMIC)
    groove = s3d.at(s3d.box("kick_groove_tool", 1200, 40, 60), y=-360, z=130)
    apron = s3d.cut(apron, groove)
    parts.append(apron)
    # back wall (+Y) and side walls
    parts.append(s3d.material(
        s3d.at(s3d.box("back_wall", 1520, 90, 426), z=110, y=335), *CERAMIC))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_wall_{tag}", 90, 570, 426), x=sx * 715, z=110), *CERAMIC))
    # sloped +X backrest insert resting on the floor slab
    parts.append(s3d.material(
        s3d.at(s3d.wedge("backrest", 220, 540, 300), x=540, z=110), *CERAMIC))
    # 3-sided top tiling flange (24 mm high), sides stepped 4 mm down to avoid coplanar fights
    parts.append(s3d.material(
        s3d.at(s3d.box("flange_back", 1520, 70, 24), y=345, z=536), *CERAMIC))
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"flange_side_{tag}", 70, 560, 24), x=sx * 725, z=536), *CERAMIC))
    # chrome drain on the basin floor + overflow plate on the -X wall
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("drain", 60, 10), x=-600, z=110), *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("overflow_plate", 80, 10), x=-675, z=300, ry=90), *CHROME))
    # chrome tub spout mounted on the +Y back wall
    spout = s3d.wire("tub_spout", [(620, 290, 470), (620, 290, 390), (600, 270, 370)], 34)
    parts.append(s3d.material(spout, *CHROME))
    return s3d.assembly("bathtub_alcove_1500", *parts)
