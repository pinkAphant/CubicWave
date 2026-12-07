"""road_overpass_rail_6x3 — 6000 x 300 x 1200 elevated highway concrete parapet & fence rail."""
import sand3d as s3d

W, D, H = 6000, 300, 1200
CONCRETE = ("concrete", "#929088")
STEEL = ("steel", "#7d858e")
GLASS = ("glass", "#9eb0bd")

PIECE_META = {"no_collider": [f"rail_bar_{i}" for i in range(6)]}


def build():
    # Concrete Jersey-style parapet base + end/mid pilasters
    base = s3d.material(s3d.at(s3d.box("parapet_base", W, D, 520), z=0), *CONCRETE)
    cap = s3d.material(s3d.at(s3d.box("parapet_cap", W, 240, 80), z=520), *CONCRETE)
    pilasters = [
        s3d.material(s3d.at(s3d.box(f"pilaster_{i}", 320, D, 760), x=px, z=0), *CONCRETE)
        for i, px in enumerate((-2840, 0, 2840))
    ]
    wall = s3d.join(base, cap, *pilasters)

    # Galvanized steel fence posts + top/bottom rails up to 1200 mm
    posts = [
        s3d.material(s3d.at(s3d.box(f"fence_post_{i}", 70, 70, 600), x=px, z=600), *STEEL)
        for i, px in enumerate((-2840, -1420, 0, 1420, 2840))
    ]
    top_rail = s3d.material(s3d.at(s3d.box("top_rail", W - 80, 60, 50), z=1150), *STEEL)
    mid_rail = s3d.material(s3d.at(s3d.box("mid_rail", W - 80, 40, 40), z=860), *STEEL)
    steel_frame = s3d.join(top_rail, mid_rail, *posts)

    # Invisible/translucent fence collider pane + horizontal guard bars
    pane = s3d.material(s3d.at(s3d.box("fence_pane", W - 120, 20, 540), z=600), *GLASS)
    bars = [
        s3d.material(s3d.at(s3d.box(f"rail_bar_{i}", W - 120, 16, 16), z=660 + i * 85), *STEEL)
        for i in range(6)
    ]
    return s3d.group("road_overpass_rail", wall, steel_frame, pane, *bars)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_OverpassRail_6x3.glb")
