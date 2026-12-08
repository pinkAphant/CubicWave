import sand3d as s3d

RUBBER = ("rubber", "#262930")
ORANGE = ("painted_metal", "#E05A24")
CHROME = ("chrome", "#D4DAE0")

LENGTH = 64
WIDTH = 22
HEIGHT = 14


def build():
    parts = []
    for name, x, material in (
        ("tethered_end_cap", -27, RUBBER),
        ("rugged_casing_rear", -17, RUBBER),
        ("raised_grip_rib", -7, RUBBER),
        ("rugged_casing_front", 3, RUBBER),
        ("orange_waterproof_band", 13, ORANGE),
    ):
        parts.append(s3d.at(s3d.material(s3d.box(name, 10, 22, 14), *material), x=x, z=0))
    tongue = s3d.at(s3d.material(s3d.box("rugged_usb_tongue", 14, 12, 10), *CHROME), x=25, z=2)
    return s3d.assembly("usb_drive_rugged_rubber", tongue, *parts)
