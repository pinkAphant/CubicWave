"""Full/double oak platform bed with plank headboard 1460x2020x980mm, headboard +Y."""
import sand3d as s3d

OAK = ("oak", "#A27446")
FABRIC = ("fabric", "#EAE6DE")


def build():
    parts = []
    for sx in (-670, 670):
        for sy in (-950, 950):
            parts.append(s3d.material(s3d.chamfer(s3d.at(s3d.box(
                f"bed_leg_{sx}_{sy}", 60, 60, 200), x=sx, y=sy, z=0), 10), *OAK))
    apron = s3d.at(s3d.material(s3d.box(
        "platform_apron", 1460, 2000, 130), *OAK), z=200)
    parts.append(s3d.chamfer(apron, 14))
    # five stepped horizontal planks on two vertical mounting stiles
    for sx in (-600, 600):
        parts.append(s3d.at(s3d.material(s3d.box(
            f"headboard_stile_{sx}", 40, 40, 644), *OAK), x=sx, y=990, z=330))
    for i in range(5):
        plank = s3d.at(s3d.material(s3d.box(
            f"headboard_plank_{i}", 1460, 60, 122), *OAK),
            y=975 + i * 4, z=334 + i * 131)
        parts.append(s3d.chamfer(plank, 8))
    matt = s3d.at(s3d.material(s3d.box(
        "full_mattress", 1370, 1900, 240), *FABRIC), z=310)
    parts.append(s3d.chamfer(matt, 22))
    return s3d.assembly("bed_full_oak_platform", *parts)
