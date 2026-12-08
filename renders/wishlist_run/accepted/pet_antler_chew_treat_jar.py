"""Clear glass apothecary jar filled with natural elk antler dog chews and biscuits."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
OAK = ("oak", "#9c6b3b")
BIRCH = ("birch", "#e8d8c0")
BISCUIT = ("oak", "#c88a48")


def build():
    parts = []
    with s3d.facets(8):
        # Clear glass apothecary jar (160 x 160 x 170)
        jar_outer = s3d.at(s3d.cylinder("glass_jar_outer", 160, 170), z=0)
        jar_cav = s3d.at(s3d.cylinder("glass_jar_cav", 140, 160), z=10)
        parts.append(s3d.material(s3d.cut(jar_outer, jar_cav), *GLASS))

        # Oak lid (z=170..190)
        lid = s3d.at(s3d.cylinder("oak_jar_lid", 160, 20), z=170)
        parts.append(s3d.material(lid, *OAK))

        # Forked birch antler chews inside jar (z=10..160)
        for i, (ax, ay, rz) in enumerate(((-28, -20, 18), (26, 18, -24), (0, 28, 6))):
            base = s3d.at(s3d.cylinder(f"antler_base_{i}", 22, 110), x=ax, y=ay, z=10, rz=rz)
            prong_a = s3d.at(s3d.cylinder(f"antler_prong_a_{i}", 16, 48), x=ax - 14, y=ay, z=108, ry=-22, rz=rz)
            prong_b = s3d.at(s3d.cylinder(f"antler_prong_b_{i}", 16, 48), x=ax + 14, y=ay, z=108, ry=22, rz=rz)
            parts.extend([
                s3d.material(base, *BIRCH),
                s3d.material(prong_a, *BIRCH),
                s3d.material(prong_b, *BIRCH),
            ])

        # A few oak biscuits nestled at the bottom
        for i, (bx, by) in enumerate(((-36, 24), (34, -26), (0, -36))):
            biscuit = s3d.at(s3d.cylinder(f"dog_biscuit_{i}", 36, 14), x=bx, y=by, z=10)
            parts.append(s3d.material(biscuit, *BISCUIT))

    return s3d.assembly("pet_antler_chew_treat_jar", *parts)
