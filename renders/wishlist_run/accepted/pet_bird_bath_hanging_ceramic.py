"""Hanging glazed ceramic garden birdbath on shepherd's-hook stand (340x340x480mm)."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
CHROME = ("chrome", "#D8DEE6")
CERAMIC = ("ceramic", "#4298B8")
WATER = ("water", "#B8ECFA")


def build():
    with s3d.facets(8):
        # Shepherd's hook base & vertical post (z=0..480)
        base = s3d.at(s3d.material(s3d.cylinder("hook_base", 140, 24), *STEEL), x=-100, z=0)
        post = s3d.at(s3d.material(s3d.cylinder("hook_post", 24, 456), *STEEL), x=-100, z=24)
        # Curved hook arm reaching +X at top
        arm = s3d.at(s3d.material(s3d.cylinder("hook_arm", 20, 120), *STEEL), x=-100, z=470, ry=90)
        tip = s3d.at(s3d.material(s3d.cylinder("hook_tip", 20, 40), *STEEL), x=20, z=440)

        # 3-chain hanger from hook tip down to ceramic bowl
        chains = []
        for i, (cx, cy) in enumerate(((20, -60), (20, 60), (20, 0))):
            ch = s3d.at(s3d.material(s3d.cylinder(f"chain_{i}", 10, 220), *CHROME), x=cx, y=cy, z=220)
            chains.append(ch)

        # Shallow glazed ceramic dish with water surface
        bowl = s3d.at(s3d.material(s3d.cone("ceramic_bowl", 180, 90, d2=340), *CERAMIC), x=20, z=130)
        water = s3d.at(s3d.material(s3d.cylinder("water_surface", 300, 16), *WATER), x=20, z=204)

    return s3d.assembly(
        "pet_bird_bath_hanging_ceramic",
        base, post, arm, tip, *chains, bowl, water,
    )
