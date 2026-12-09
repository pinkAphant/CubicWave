"""Natural sand-filled wooden-framed ant habitat with layered substrate."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
GLASS = ("glass", "#E6F4FA")
SAND_LIGHT = ("sand", "#E0C088")
SAND_DARK = ("sand", "#C87A42")

W, D, H = 260, 85, 210


def build():
    parts = []
    # Oak base plinth (260 x 85 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("oak_base_plinth", W, D, 24), *OAK), z=0))
    # Oak top cap (260 x 85 x 20 at z=190)
    parts.append(s3d.at(s3d.material(s3d.box("oak_top_cap", W, D, 20), *OAK), z=190))
    # 4 corner oak posts (20 x 20 x 146 at z=24..190)
    for px in (-120, 120):
        for py in (-32, 32):
            parts.append(s3d.at(s3d.material(s3d.box(f"oak_post_{px}_{py}", 20, 20, 146), *OAK), x=px, y=py, z=24))
    # Front & back glass panes (200 x 8 x 146)
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_front", 200, 8, 146), *GLASS), y=-32, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_back", 200, 8, 146), *GLASS), y=32, z=24))
    # Left & right glass panes (8 x 45 x 146)
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_left", 8, 45, 146), *GLASS), x=-120, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane_right", 8, 45, 146), *GLASS), x=120, z=24))
    # Layered sand substrate (216 x 45 x 48 at z=24..72)
    parts.append(s3d.at(s3d.material(s3d.box("sand_layer_light", 216, 45, 28), *SAND_LIGHT), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("sand_layer_dark", 216, 45, 20), *SAND_DARK), z=52))
    return s3d.assembly("pet_ant_terrarium_sand_castle", *parts)
