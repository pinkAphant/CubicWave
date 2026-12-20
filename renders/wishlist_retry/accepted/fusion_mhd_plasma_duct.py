"""MHD power-generation test duct seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
COPPER = ("copper", "#C67B48")
MAGENTA = ("painted_metal", "#8C3626")
CORE = ("light", "#FF52C8")


def build():
    parts = []
    # I-beam cradle rail (1450 x 680 x 920)
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_foot_{i}", 1450, 140, 40), *STEEL), y=sy * 270, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_web_{i}", 1450, 36, 220), *STEEL), y=sy * 270, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_top_{i}", 1450, 140, 40), *STEEL), y=sy * 270, z=260))
        # Electromagnet yoke pillar + crown
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_pillar_l_{i}", 120, 120, 540), *MAGENTA), x=-420, y=sy * 270, z=300))
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_pillar_r_{i}", 120, 120, 540), *MAGENTA), x=420, y=sy * 270, z=300))
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_crown_{i}", 960, 120, 80), *MAGENTA), y=sy * 270, z=840))

    # Flared copper plasma channel (hollowed box)
    chan_outer = s3d.at(s3d.box("plasma_channel", 1100, 420, 260), z=300)
    chan_cut = s3d.at(s3d.box("plasma_channel_cut", 1120, 340, 180), z=340)
    parts.append(s3d.material(s3d.cut(chan_outer, chan_cut), *COPPER))

    # Glowing plasma core bar
    parts.append(s3d.at(s3d.material(s3d.box("plasma_core", 1020, 180, 100), *CORE), z=340))

    return s3d.assembly("fusion_mhd_plasma_duct", *parts)
