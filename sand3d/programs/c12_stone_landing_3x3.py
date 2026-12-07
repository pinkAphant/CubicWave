"""Exact 3 x 3 m stone landing; walking surface is local Z = 600 mm."""
import sand3d as s3d

WALKING_SURFACE_MM = 600
STONE = ("concrete", "#AAA294")
BOTTOM_SOCKET = {"position_mm": (0, 0, 0), "yaw": 0}
TOP_SOCKET = {"position_mm": (0, 0, 600), "yaw": 0}


def build():
    slab = s3d.box("stone_landing_slab", 3000, 3000, WALKING_SURFACE_MM)
    s3d.chamfer(slab, 20, "top side")
    s3d.material(slab, *STONE)
    return s3d.assembly("c12_stone_landing_3x3", slab)


PIECE_META = {"root_extras": {"walkingSurfaceMm": WALKING_SURFACE_MM,
                              "topSocket": TOP_SOCKET}}


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_landing_3x3.glb")
