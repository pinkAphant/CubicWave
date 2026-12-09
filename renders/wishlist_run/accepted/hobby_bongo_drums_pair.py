"""Connected pair of wooden bongo drums with rawhide heads and chrome rims."""
import sand3d as s3d

OAK = ("oak", "#9C5B2D")
FABRIC = ("fabric", "#F2EAD8")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Wood center block connecting the two drums at z=0..120
    parts.append(s3d.at(s3d.material(s3d.box("center_block", 120, 120, 120), *OAK), z=0))

    with s3d.facets(8):
        # Left drum (d=180, h=190) and right drum (d=140, h=160)
        for side, cx, d, h in [("left", -130, 180, 190), ("right", 130, 140, 160)]:
            shell = s3d.material(s3d.cone(f"bongo_shell_{side}", d - 16, h - 12, d), *OAK)
            head = s3d.at(s3d.material(s3d.cylinder(f"bongo_head_{side}", d, 12), *FABRIC), z=h - 12)
            rim = s3d.at(s3d.material(s3d.tube(f"bongo_rim_{side}", d + 8, d - 12, 12), *CHROME), z=h - 12)
            parts.extend([s3d.at(shell, x=cx, z=0), head, rim])

            # 4 tension rods per drum (8 total)
            for i in range(4):
                import math
                ang = math.radians(i * 90)
                rx = int(round((d // 2 + 2) * math.cos(ang)))
                ry = int(round((d // 2 + 2) * math.sin(ang)))
                parts.append(s3d.at(s3d.material(s3d.box(f"tension_rod_{side}_{i}", 10, 10, h - 20), *CHROME), x=cx + rx, y=ry, z=10))

    return s3d.assembly("hobby_bongo_drums_pair", *parts)
