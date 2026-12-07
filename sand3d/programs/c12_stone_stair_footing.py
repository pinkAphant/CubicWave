"""Stackable 1500 x 1500 x 600 mm stone footing/pier with coincident sockets."""
import sand3d as s3d

HEIGHT_MM = 600
BOTTOM_SOCKET = {"position_mm": (0, 0), "up_mm": 0}
TOP_SOCKET = {"position_mm": (0, 0), "up_mm": 600}
STONE = ("concrete", "#918A7D")


def build():
    block = s3d.box("stackable_stone_footing", 1500, 1500, HEIGHT_MM)
    s3d.chamfer(block, 25, "top side")
    s3d.material(block, *STONE)
    return s3d.assembly("c12_stone_stair_footing", block)


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_stair_footing.glb")
