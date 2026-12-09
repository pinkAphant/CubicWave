"""Indoor cycling spin bike with heavy perimeter-weighted flywheel."""
import sand3d as s3d

FRAME = ("painted_metal", "#23262C")
CHROME = ("chrome", "#DCE2E8")
LEATHER = ("leather", "#1E2024")
RUBBER = ("rubber", "#181A1E")


def build():
    parts = []
    # Front and rear stabilizer feet at z=0..36
    parts.append(s3d.at(s3d.material(s3d.box("foot_front", 64, 540, 36), *FRAME), y=-440, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_rear", 64, 420, 36), *FRAME), y=440, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_bridge", 56, 920, 44), *FRAME), z=24))

    # Front upright mast + rear seatpost mast
    parts.append(s3d.at(s3d.material(s3d.box("front_mast", 56, 56, 960), *FRAME), y=-340, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("rear_mast", 52, 52, 620), *FRAME), y=380, z=36))

    # Heavy chrome flywheel (20 kg) at front
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flywheel", 420, 48), *CHROME), y=-364, z=260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flywheel_hub", 120, 68), *FRAME), y=-374, z=200, rx=90))

    # Central frame beam + crankset + pedals
    parts.append(s3d.at(s3d.material(s3d.box("center_beam", 56, 760, 56), *FRAME), y=20, z=320))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_ring", 220, 24), *FRAME), x=-12, y=20, z=348, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("pedal_l", 90, 64, 20), *RUBBER), x=-90, y=-60, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("pedal_r", 90, 64, 20), *RUBBER), x=90, y=100, z=340))

    # Leather racing saddle
    parts.append(s3d.at(s3d.material(s3d.box("saddle", 160, 280, 64), *LEATHER), y=380, z=656))

    # Bullhorn handlebars + console
    parts.append(s3d.at(s3d.material(s3d.box("handlebar_cross", 480, 36, 36), *FRAME), y=-340, z=996))
    parts.append(s3d.at(s3d.material(s3d.box("grip_l", 36, 180, 36), *RUBBER), x=-240, y=-400, z=996))
    parts.append(s3d.at(s3d.material(s3d.box("grip_r", 36, 180, 36), *RUBBER), x=240, y=-400, z=996))
    parts.append(s3d.at(s3d.material(s3d.box("console", 120, 80, 48), *FRAME), y=-340, z=1040))

    return s3d.assembly("hobby_stationary_spin_bike", *parts)
