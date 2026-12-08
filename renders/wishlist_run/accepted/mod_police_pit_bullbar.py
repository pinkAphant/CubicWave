"""Heavy steel police PIT push-bumper with rubber pads and tubular headlight guards."""
import sand3d as s3d

STEEL = ("steel", "#242628")
RUBBER = ("rubber", "#1e2024")


def build():
    parts = []
    # Vertical upright steel plates
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_plate_{sx}", 120, 360, 580), *STEEL), x=sx * 820, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rubber_pad_{sx}", 100, 320, 420), *RUBBER), x=sx * 820, z=80))

    # Horizontal tubular headlight wrap guards (10-gon)
    with s3d.facets(10):
        for gz in (180, 340, 500):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"guard_bar_{gz}", 44, 1640), *STEEL), x=-820, z=gz, ry=90))

    # Central steel crossbar spine
    parts.append(s3d.at(s3d.material(s3d.box("center_spine", 1520, 80, 120), *STEEL), z=240))
    asm = s3d.assembly("mod_police_pit_bullbar", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
