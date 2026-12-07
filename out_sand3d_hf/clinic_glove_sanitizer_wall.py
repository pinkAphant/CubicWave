"""Wall-mounted clinic triple glove-box holder and hand-sanitizer dispenser (480x130x420mm)."""
import sand3d as s3d

WHITE_METAL = ("painted_metal", "#EFF2F0")
WHITE_PLASTIC = ("plastic", "#F4F6F4")
TEAL = ("plastic", "#2E8C8E")
GLASS = ("glass", "#D5EDF2")
DARK = ("plastic", "#23262A")


def build():
    # Back mounting rail connecting glove rack (left) and sanitizer dispenser (right)
    mount_rail = s3d.at(s3d.material(s3d.box("wall_mount_rail", 460, 16, 360), *WHITE_METAL), x=0, y=57, z=30)

    # Triple glove-box rack on left (x=-110)
    rack_frame = s3d.at(s3d.material(s3d.box("glove_rack_frame", 260, 110, 420), *WHITE_METAL), x=-110, y=0, z=0)
    parts = [mount_rail, rack_frame]

    for i, gz in enumerate([16, 150, 284]):
        carton = s3d.at(s3d.material(s3d.box(f"glove_carton_{i+1}", 236, 98, 118), *TEAL), x=-110, y=-8, z=gz)
        slot = s3d.at(s3d.material(s3d.box(f"glove_pull_slot_{i+1}", 130, 12, 46), *WHITE_PLASTIC), x=-110, y=-54, z=gz + 36)
        parts.extend([carton, slot])

    # Automatic sanitizer dispenser on right (x=+160 -> total width 480mm)
    dispenser = s3d.at(s3d.material(s3d.chamfer(s3d.box("sanitizer_dispenser", 160, 114, 280), 4), *WHITE_PLASTIC), x=160, y=2, z=100)
    window = s3d.at(s3d.material(s3d.box("sanitizer_window", 50, 12, 120), *GLASS), x=160, y=-52, z=190)
    nozzle = s3d.at(s3d.material(s3d.box("sanitizer_nozzle", 28, 24, 20), *DARK), x=160, y=-30, z=84)
    drip_tray = s3d.at(s3d.material(s3d.box("sanitizer_drip_tray", 160, 124, 16), *WHITE_PLASTIC), x=160, y=-3, z=20)
    parts.extend([dispenser, window, nozzle, drip_tray])

    return s3d.assembly("clinic_glove_sanitizer_wall", *parts)
