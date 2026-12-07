"""Cast-iron engine block bolted to a red 4-caster rolling steel workshop engine stand (780x880x1040 mm)."""
import sand3d as s3d

STAND_RED = ("painted_metal", "#B32B24")
IRON = ("steel", "#5A4030")
WHEEL = ("rubber", "#222426")


def build():
    parts = []
    # Rolling H-frame base & 4 caster wheels
    with s3d.facets(12):
        for wx in (-340, 340):
            for wy in (-390, 390):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 74, 34), *WHEEL), x=wx, y=wy, z=37, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("base_l", 60, 820, 60), *STAND_RED), x=-340, z=72))
    parts.append(s3d.at(s3d.material(s3d.box("base_r", 60, 820, 60), *STAND_RED), x=340, z=72))
    parts.append(s3d.at(s3d.material(s3d.box("base_cross", 740, 65, 65), *STAND_RED), y=290, z=72))
    # Upright angled post & rotating mounting head
    parts.append(s3d.at(s3d.material(s3d.box("upright", 72, 72, 760), *STAND_RED), y=290, z=132, rx=-8))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("head_tube", 72, 220), *STAND_RED), y=220, z=845, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("mount_plate", 220, 24, 220), *STAND_RED), y=125, z=735))
    # Suspended engine block
    parts.append(s3d.at(s3d.material(s3d.box("eng_block", 240, 440, 290), *IRON), y=-105, z=705))
    parts.append(s3d.at(s3d.material(s3d.box("eng_head", 225, 430, 95), *IRON), y=-105, z=990))
    asm = s3d.assembly("engine_block_on_stand", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
