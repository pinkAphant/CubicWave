"""Headband-mounted magnifying jeweler's visor with flip-down twin lens plate and LED pod."""
import sand3d as s3d

PLASTIC = ("plastic", "#2E323A")
GLASS = ("glass", "#E2F2FA")
LED = ("light", "#FFF4D4")


def build():
    parts = []
    # Headband arch seated at z=0 (width 185 mm)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"headband_arm_{sx}", 16, 22, 78), *PLASTIC), x=sx * 84, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("headband_crown", 185, 22, 16), *PLASTIC), z=62))

    # Flip-down twin lens plate on revolute hinge
    lens_frame = s3d.at(s3d.material(s3d.box("visor_lens_frame", 156, 12, 48), *PLASTIC), y=-18, z=18)
    lens_glass = s3d.at(s3d.material(s3d.box("visor_lens_glass", 140, 10, 34), *GLASS), y=-18, z=25)
    visor_grp = s3d.group("visor_flip_group", lens_frame, lens_glass)
    parts.append(s3d.joint("loupe_visor_hinge", visor_grp, on=s3d.bbox(parts[1], "-Y-Z"), kind="revolute", axis="X", range=(0, 55)))

    # Front LED pod
    parts.append(s3d.at(s3d.material(s3d.box("led_pod", 48, 24, 22), *PLASTIC), y=-18, z=68))
    parts.append(s3d.at(s3d.material(s3d.box("led_emitter", 36, 10, 12), *LED), y=-26, z=73))
    return s3d.assembly("jeweler_visor_loupe", *parts)
