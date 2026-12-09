"""Clear pocket mint dispenser box with hinged flip-cap and visible mints."""
import sand3d as s3d

WIDTH = 38
DEPTH = 18
HEIGHT = 68
GLASS_H = 52
CAP_H = 16

GLASS = ("glass", "#EAF5F8")
ORANGE = ("plastic", "#E85D2A")
MINT = ("snow", "#F8FAF5")


def build():
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cylinder("clear_pocket_body", WIDTH, GLASS_H), *GLASS), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("orange_flip_cap", WIDTH, CAP_H), *ORANGE), z=GLASS_H)
        mints = [
            s3d.at(s3d.material(s3d.cylinder(f"stacked_mint_{i}", 12, 10), *MINT), x=-8, y=-2, z=4 + i * 10)
            for i in range(4)
        ]
    return s3d.assembly("mint_dispenser_flip_box", body, cap, *mints)
