"""Rust oil-drum BBQ grill on angled steel legs with hinged lid and grate 1180x680x1080 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#3A3E44")
RUST = ("painted_metal", "#7E432B")
GRATE = ("brushed_steel", "#7A828A")
EMBER = ("light", "#FF5C18")


def build():
    parts = []
    for sx in (-440, 440):
        for sy in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 660), *DRUM), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 920, 480, 32), *RUST), z=240))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grill_body", 560, 980), *DRUM), x=-490, z=820, ry=90))
        parts.append(s3d.at(s3d.material(s3d.tube("smoke_pipe", 110, 84, 340), *DRUM), x=420, y=140, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("grill_grate", 900, 460, 24), *GRATE), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("coals", 760, 340, 60), *EMBER), z=740))
    return s3d.assembly("campfire_drum_bbq", *parts)
