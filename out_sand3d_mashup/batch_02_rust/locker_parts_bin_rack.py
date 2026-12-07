"""Industrial slanted parts-bin storage rack with twelve sorted scrap trays 1320x560x1740 mm."""
import sand3d as s3d

FRAME = ("steel", "#3E4348")
BIN_A = ("painted_metal", "#2E5E8A")
BIN_B = ("painted_metal", "#A83A2C")
BIN_C = ("painted_metal", "#C69428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 64, 560, 1740), *FRAME), x=-628, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 64, 560, 1740), *FRAME), x=628, z=0))
    for row, rz in enumerate((160, 560, 960, 1360)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{row}", 1256, 60, 44), *FRAME), z=rz))
        for col, cx in enumerate((-380, 0, 380)):
            mat = BIN_A if (row+col)%3==0 else (BIN_B if (row+col)%3==1 else BIN_C)
            parts.append(s3d.at(s3d.material(s3d.box(f"bin_{row}_{col}", 320, 420, 220), *mat), x=cx, z=rz + 44))
    return s3d.assembly("locker_parts_bin_rack", *parts)
