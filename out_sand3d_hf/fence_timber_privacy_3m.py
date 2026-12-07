"""Suburban backyard 3000mm dog-ear pine plank privacy fence panel on C12 span
at z=0 (3000x140x1950mm). Walnut posts, three pine backer rails, and 19
chamfered-top pine privacy planks with reveal gaps to avoid coplanar fighting.
"""
import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
PINE = ("pine", "#C9A86A")


def build():
    parts = []
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        parts.append(s3d.material(
            s3d.at(s3d.box(f"post_{tag}", 120, 140, 1950), x=sx * 1440, z=0),
            *WALNUT))
    for zr, tag in ((300, "bot"), (980, "mid"), (1660, "top")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"backer_rail_{tag}", 2760, 40, 90), x=0, y=12, z=zr),
            *PINE))
    for k in range(19):
        xc = -1308 + k * 145
        plank = s3d.chamfer(s3d.box(f"plank_{k}", 145, 24, 1900), 6, edges="top")
        parts.append(s3d.material(s3d.at(plank, x=xc, y=-20, z=50), *PINE))
    return s3d.assembly("fence_timber_privacy_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_timber_privacy_3m.glb")
