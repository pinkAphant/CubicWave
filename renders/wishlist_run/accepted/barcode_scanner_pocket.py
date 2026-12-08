"""Pocket wireless barcode/QR scanner wand with recessed scan window and trigger."""
import sand3d as s3d

PLASTIC = ("plastic", "#2C3038")
RUBBER = ("rubber", "#1B1E24")
RED = ("light", "#FF3838")


def build():
    parts = []
    # Lower grip handle seated at z=0
    grip = s3d.at(s3d.material(s3d.box("scanner_grip", 26, 26, 64), *PLASTIC), y=6, z=0)
    parts.append(grip)

    # Upper scanner head (44 x 26 x 48 at z=64..112)
    head = s3d.at(s3d.material(s3d.box("scanner_head", 44, 26, 48), *PLASTIC), y=0, z=64)
    # Recessed front scan window cavity on -Y face
    win_cut = s3d.at(s3d.box("scan_window_cut", 32, 10, 28), y=-10, z=74)
    head = s3d.cut(head, win_cut)
    parts.append(head)

    # Glowing red scan window pane seated inside cavity
    scan_win = s3d.at(s3d.material(s3d.box("scan_window_pane", 30, 10, 26), *RED), y=-6, z=75)
    parts.append(scan_win)

    # Thumb trigger on +Y face of grip
    trigger = s3d.at(s3d.material(s3d.box("thumb_trigger", 16, 10, 20), *RUBBER), y=18, z=42)
    parts.append(trigger)

    return s3d.assembly("barcode_scanner_pocket", *parts)
