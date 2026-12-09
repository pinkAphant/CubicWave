"""Glass cloche dome with spring butterflies and mossy branch."""
import sand3d as s3d

OAK = ("oak", "#A47647")
GLASS = ("glass", "#E6F4F8")
MOSS = ("moss", "#4E7A3E")
BARK = ("bark", "#6B4A2E")
BLUE = ("plastic", "#38BDF8")
PINK = ("plastic", "#F472B6")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cloche_oak_base", 160, 24), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cloche_moss_island", 110, 18), *MOSS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_trunk", 16, 110), *BARK), z=42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_arm", 12, 70), *BARK), x=-35, z=110, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_arm_r", 12, 60), *BARK), x=10, z=130, ry=-90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_bell_dome", 148, 200), *GLASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_finial", 24), *GLASS), z=224))
        for i, (bx, by, bz, mat) in enumerate(((-40, 0, 110, BLUE), (40, 0, 130, PINK), (0, -30, 152, PINK), (0, 30, 152, BLUE))):
            parts.append(s3d.at(s3d.material(s3d.box(f"butterfly_body_{i}", 10, 10, 10), *mat), x=bx, y=by, z=bz))
            parts.append(s3d.at(s3d.material(s3d.box(f"butterfly_wing_l_{i}", 22, 16, 4), *mat), x=bx - 14, y=by, z=bz + 3))
            parts.append(s3d.at(s3d.material(s3d.box(f"butterfly_wing_r_{i}", 22, 16, 4), *mat), x=bx + 14, y=by, z=bz + 3))
    return s3d.assembly("easter_butterfly_cloche_dome", *parts)
