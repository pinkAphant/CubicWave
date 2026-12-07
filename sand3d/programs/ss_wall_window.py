"""ss_wall_window — C12 station wall with viewport: 3000 x 200 x 3000.

1600 x 1200 opening cut at sill z 900 (tool overshoots 204 in Y); clear glass
pane 1600 x 24 x 1200 (no_collider), steel mullion bar 60 x 160 x 1200, and a
slate sill liner recessed 2 mm under the opening. The slab is part "wall".
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")
GLASS = ("glass", "#cfe8ff")

PIECE_META = {"no_collider": ["window_pane"]}


def build():
    wall = s3d.material(s3d.box("wall", 3000, 200, 3000), *CHALK, roughness=0.9)
    wall = s3d.cut(wall,
                   s3d.at(s3d.box("viewport_cut", 1600, 204, 1200), z=900),
                   s3d.at(s3d.box("sill_pocket", 1704, 26, 64), y=-89, z=838))

    pane = s3d.material(s3d.at(s3d.box("window_pane", 1600, 24, 1200), z=900),
                        *GLASS, opacity=0.28)
    mullion = s3d.material(s3d.at(s3d.box("window_mullion", 60, 160, 1200), z=900), *STEEL)
    sill = s3d.material(s3d.at(s3d.box("window_sill", 1700, 18, 62), y=-89, z=838), *SLATE)
    return s3d.assembly("ss_wall_window", wall, pane, mullion, sill)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_window_3x3.glb")
