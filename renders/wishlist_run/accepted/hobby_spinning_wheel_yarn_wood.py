"""Traditional wooden Saxon spinning wheel for yarn (620x420x860mm)."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
DARK_OAK = ("oak", "#6E4427")
WOOL = ("fabric", "#F28AB2")


def build():
    parts = []
    # 3 turned legs seated at z=0
    for lx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{lx}", 40, 40, 420), *OAK), x=lx, y=-180, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b", 40, 40, 420), *OAK), x=0, y=180, z=0))
    # Angled bench seat
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 620, 220, 36), *OAK), y=-60, z=420))
    # Spoked drive wheel (large, on left)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("drive_wheel", 420, 24), *OAK), x=-240, y=0, z=420, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 60, 40), *DARK_OAK), x=-260, y=0, z=420, ry=90))
    # Flyer assembly with wool bobbin
    parts.append(s3d.at(s3d.material(s3d.box("flyer_post", 40, 40, 440), *DARK_OAK), x=180, y=0, z=420))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wool_bobbin", 120, 160), *WOOL), x=180, y=0, z=620))
    # Foot treadle
    parts.append(s3d.at(s3d.material(s3d.box("treadle", 200, 120, 20), *DARK_OAK), x=0, y=-40, z=60))
    return s3d.assembly("hobby_spinning_wheel_yarn_wood", *parts)
