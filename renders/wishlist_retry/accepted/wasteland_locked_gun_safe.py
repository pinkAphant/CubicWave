"""Heavy steel combination gun safe with hinged door and brass 3-spoke wheel."""
import sand3d as s3d

STEEL = ("painted_metal", "#2E3238")
STEEL_DARK = ("painted_metal", "#23262B")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Thick-walled steel cabinet (680 x 500 x 1520)
    outer = s3d.box("safe_cabinet_outer", 680, 500, 1520)
    inner_cut = s3d.at(s3d.box("safe_cabinet_cavity", 600, 440, 1440), x=0, y=-40, z=40)
    cabinet = s3d.at(s3d.material(s3d.cut(outer, inner_cut), *STEEL), z=0)
    parts.append(cabinet)

    # Hinged front door (closed position)
    door_panel = s3d.at(s3d.material(s3d.box("safe_door_panel", 640, 44, 1480), *STEEL_DARK), x=0, y=-264, z=20)
    dial_ring = s3d.at(s3d.material(s3d.extrude("safe_combo_dial", s3d.polygon(12, 110), 36), *BRASS), x=-120, y=-282, z=960, rx=90)
    wheel_ring = s3d.at(s3d.material(s3d.extrude("safe_vault_wheel", s3d.polygon(12, 240), 32), *BRASS), x=60, y=-282, z=760, rx=90)
    wheel_hub = s3d.at(s3d.material(s3d.extrude("safe_vault_hub", s3d.polygon(8, 70), 48), *BRASS), x=60, y=-286, z=760, rx=90)
    spoke_h = s3d.at(s3d.material(s3d.box("safe_spoke_h", 220, 16, 24), *BRASS), x=60, y=-314, z=748)
    spoke_v = s3d.at(s3d.material(s3d.box("safe_spoke_v", 24, 16, 220), *BRASS), x=60, y=-314, z=650)
    door_group = s3d.group("safe_door_group", door_panel, dial_ring, wheel_ring, wheel_hub, spoke_h, spoke_v)
    parts.append(s3d.joint("safe_door_hinge", door_group, on=s3d.bbox(cabinet, "-X-Y"), kind="revolute", axis="Z", range=(0, 100)))

    return s3d.assembly("wasteland_locked_gun_safe", *parts)
