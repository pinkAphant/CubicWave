"""Six-wheel autonomous wasteland courier rover with rocker-bogie chassis."""
import sand3d as s3d

ALU = ("aluminium", "#A2A8AE")
RUBBER = ("rubber", "#222426")
BLUE = ("painted_metal", "#2E5A88")
GREEN = ("light", "#44DD66")

WHEEL_D = 220
WHEEL_W = 70


def build():
    parts = []
    # Six knobby rubber wheels (3 per side, 680 mm total Y width)
    with s3d.facets(16):
        for side, wx in [("left", -235), ("right", 235)]:
            for idx, wy in enumerate((-275, 0, 275)):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"rover_wheel_{side}_{idx}", WHEEL_D, WHEEL_W), *RUBBER),
                    x=wx - WHEEL_W // 2,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                parts.append(wheel)

    # Aluminium rocker-bogie chassis (z=110..220)
    chassis = s3d.at(s3d.material(s3d.box("rover_chassis", 400, 620, 110), *ALU), z=110)
    parts.append(chassis)

    # Locked blue cargo bin (z=220..480)
    cargo_bin = s3d.at(s3d.material(s3d.box("rover_cargo_bin", 440, 520, 260), *BLUE), z=220)
    parts.append(cargo_bin)

    # Stereo camera mast (z=480..620)
    with s3d.facets(16):
        mast = s3d.at(s3d.material(s3d.cylinder("rover_cam_mast", 44, 100), *ALU), x=0, y=-180, z=480)
        cam_head = s3d.at(s3d.material(s3d.box("rover_cam_head", 180, 70, 40), *ALU), x=0, y=-180, z=580)
        parts.extend([mast, cam_head])

    for side, lx in [("left", -60), ("right", 60)]:
        lens = s3d.at(s3d.material(s3d.box(f"rover_cam_lens_{side}", 36, 16, 24), *GREEN), x=lx, y=-218, z=588)
        parts.append(lens)

    return s3d.assembly("robotics_wheeled_courier_bot", *parts)
