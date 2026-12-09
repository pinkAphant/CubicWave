"""Oak water-resistance indoor rowing machine with circular water flywheel tank."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
GLASS = ("glass", "#D8EEF4")
WATER = ("water", "#38A8C8")
RUBBER = ("rubber", "#1E2024")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Front floor skids (z=0..40)
    for side, sx in (("left", -220), ("right", 220)):
        skid = s3d.at(s3d.material(s3d.box(f"front_skid_{side}", 48, 520, 40), *OAK), x=sx, y=-820, z=0)
        parts.append(skid)

    # Front oak uprights supporting flywheel tank
    for side, sx in (("left", -110), ("right", 110)):
        upright = s3d.at(s3d.material(s3d.box(f"tank_upright_{side}", 36, 220, 420), *OAK), x=sx, y=-820, z=40)
        parts.append(upright)

    # Circular polycarbonate water flywheel tank (axis along X)
    with s3d.facets(12):
        tank_outer = s3d.at(
            s3d.material(s3d.cylinder("water_tank_glass", 420, 180), *GLASS),
            x=-90, y=-820, z=250, ry=90,
        )
        tank_water = s3d.at(
            s3d.material(s3d.cylinder("water_tank_liquid", 380, 140), *WATER),
            x=-70, y=-820, z=250, ry=90,
        )
        parts.extend([tank_outer, tank_water])

    # Oak monorail spine (z=120..180)
    spine = s3d.at(s3d.material(s3d.box("oak_monorail_spine", 110, 1960, 60), *OAK), x=0, y=70, z=120)
    parts.append(spine)

    # Rear floor skids (z=0..40)
    for side, sx in (("left", -220), ("right", 220)):
        skid = s3d.at(s3d.material(s3d.box(f"rear_skid_{side}", 48, 520, 40), *OAK), x=sx, y=790, z=0)
        parts.append(skid)

    # Rear oak uprights supporting seat rail (z=40..120)
    for side, sx in (("left", -180), ("right", 180)):
        upright = s3d.at(s3d.material(s3d.box(f"rear_upright_{side}", 40, 220, 80), *OAK), x=sx, y=790, z=40)
        parts.append(upright)

    # Sliding rubber seat on steel roller
    seat = s3d.at(s3d.material(s3d.box("rowing_seat", 320, 280, 70), *RUBBER), x=0, y=340, z=180)
    parts.append(seat)

    # Footrests with rubber straps
    for side, sx in (("left", -140), ("right", 140)):
        foot = s3d.at(s3d.material(s3d.box(f"footrest_{side}", 120, 180, 24), *OAK), x=sx, y=-520, z=180, rx=25)
        strap = s3d.at(s3d.material(s3d.box(f"foot_strap_{side}", 110, 24, 12), *RUBBER), x=sx, y=-520, z=204)
        parts.extend([foot, strap])

    # Pull handle on steel rail
    handle = s3d.at(s3d.material(s3d.box("pull_handle", 260, 32, 32), *RUBBER), x=0, y=-360, z=260)
    parts.append(handle)

    return s3d.assembly("hobby_rowing_machine_wood_water", *parts)
