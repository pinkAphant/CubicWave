"""Complete enterable igloo_9m assembly: shell, tunnel, hinged door, furniture."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sand3d as s3d
import c12_igloo_shell_9m as shell
import c12_igloo_tunnel as tunnel
import c12_igloo_door as door
import c12_igloo_furniture as furniture
from c12_igloo_common import place_radial

ENTRY_ANGLE_DEG = 300
DOOR_RADIAL_MM = 4300
TUNNEL_BACK_RADIAL_MM = 4400
PLACEMENTS = (
    {"id": "c12_igloo_shell_9m", "position_mm": (0, 0, 0), "yaw": 0},
    {"id": "c12_igloo_tunnel", "position_mm": (2200, -2200 * 3 ** 0.5, 0), "yaw": 1},
    {"id": "c12_igloo_door", "position_mm": (2150, -2150 * 3 ** 0.5, 0), "yaw": 1},
    {"id": "c12_igloo_furniture", "position_mm": (0, 0, 0), "yaw": 0},
)

PIECE_META = {
    "colliderMode": "trimesh",
    "root_extras": {"workOrder": "WO-C12-013", "recipe": "igloo_9m",
                    "entryJoint": "inner_door_hinge", "clearInteriorMm": 9000},
}


def build():
    parts = [shell.build(),
             place_radial(tunnel.build(), TUNNEL_BACK_RADIAL_MM, ENTRY_ANGLE_DEG),
             place_radial(door.build(), DOOR_RADIAL_MM, ENTRY_ANGLE_DEG),
             furniture.build()]
    return s3d.assembly("c12_igloo_9m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_9m.glb")
