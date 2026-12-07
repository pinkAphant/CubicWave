"""Stacked burlap sandbag bunker cover wall with timber backing stakes 2040x820x1120 mm."""
import sand3d as s3d

BAG = ("fabric", "#A4926E")
BAG2 = ("fabric", "#8E7E5C")
WOOD = ("oak", "#7A5534")


def build():
    parts = []
    for row in range(5):
        rz = row * 210
        off = 160 if row % 2 else 0
        for bx in (-720, -240, 240, 720):
            parts.append(s3d.at(s3d.material(s3d.box(f"bag_{row}_{bx}", 440, 360, 200), *(BAG if (row+bx)%2==0 else BAG2)), x=bx + off//3, y=-140, z=rz))
            parts.append(s3d.at(s3d.material(s3d.box(f"bag_b_{row}_{bx}", 440, 360, 200), *(BAG2 if (row+bx)%2==0 else BAG)), x=bx - off//3, y=180, z=rz))
    for px in (-820, 0, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"stake_{px}", 80, 80, 1120), *WOOD), x=px, y=360, z=0))
    return s3d.assembly("barricade_sandbag_wall", *parts)
