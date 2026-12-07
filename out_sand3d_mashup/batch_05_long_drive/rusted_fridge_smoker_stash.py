"""Stripped rusted refrigerator repurposed as a desert smoker/stash locker with stovepipe and padlock (740x690x1940 mm)."""
import sand3d as s3d

RUST_BODY = ("steel", "#6A3D24")
PIPE = ("steel", "#3A3E42")
BRASS = ("brass", "#C49A3E")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("body", 740, 640, 1540), *RUST_BODY))
    parts.append(s3d.at(s3d.material(s3d.box("door", 720, 60, 1460), *RUST_BODY), y=-335, z=40))
    # Welded padlock hasp & brass lock
    parts.append(s3d.at(s3d.material(s3d.box("hasp", 110, 20, 42), *PIPE), x=-340, y=-368, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 46, 24, 58), *BRASS), x=-355, y=-378, z=795))
    # Top smoke chimney pipe + rain cap
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney", 115, 360), *PIPE), x=140, z=1540))
        parts.append(s3d.at(s3d.material(s3d.cone("rain_cap", 185, 55, d2=24), *PIPE), x=140, z=1890))
    asm = s3d.assembly("rusted_fridge_smoker_stash", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
