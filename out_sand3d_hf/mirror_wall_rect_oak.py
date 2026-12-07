"""mirror_wall_rect_oak — 660x38x920 mm mitered chamfered oak wall mirror."""
import sand3d as s3d

OAK = ("oak", "#A47647")
GLASS = ("glass", "#D6E4EC")
BIRCH = ("birch", "#B89A70")


def build():
    parts = []
    # 55 mm chamfered perimeter frame, 38 deep; rails span between the stiles
    for sx, tag in ((-1, "l"), (1, "r")):
        stile = s3d.material(s3d.chamfer(s3d.box(f"stile_{tag}", 55, 38, 920), 5), *OAK)
        parts.append(s3d.at(stile, x=sx * 302, z=0))
    for z, tag in ((0, "bottom"), (865, "top")):
        rail = s3d.material(s3d.chamfer(s3d.box(f"rail_{tag}", 549, 38, 55), 5), *OAK)
        parts.append(s3d.at(rail, z=z))
    # recessed glass pane + backing board, edges seated in the frame rabbet
    backer = s3d.material(s3d.box("backing_board", 552, 8, 864), *BIRCH)
    parts.append(s3d.at(backer, y=11, z=53))
    glass = s3d.material(s3d.box("mirror_glass", 556, 10, 868), *GLASS)
    parts.append(s3d.at(glass, y=-13, z=51))
    return s3d.assembly("mirror_wall_rect_oak", *parts)
