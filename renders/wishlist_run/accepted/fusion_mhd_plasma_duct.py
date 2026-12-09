"""Magnetohydrodynamic (MHD) power-generation test duct with flared plasma channel."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
COPPER = ("copper", "#C67B48")
RED_YOKE = ("painted_metal", "#8C3626")
PLASMA = ("light", "#FF8C42")


def build():
    parts = []
    # I-beam steel cradle seated at z=0
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_foot_{sx}", 220, 680, 48), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_web_{sx}", 48, 120, 320), *STEEL), x=sx, z=48))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_cap_{sx}", 220, 240, 48), *STEEL), x=sx, z=368))

    # Flared copper plasma channel (hollowed via cut)
    with s3d.facets(14):
        chan_outer = s3d.material(s3d.cone("plasma_channel_outer", 240, 520, d2=420), *COPPER)
        chan_inner = s3d.at(s3d.cone("plasma_channel_bore", 160, 540, d2=320), z=-10)
        chan = s3d.cut(chan_outer, chan_inner)
        parts.append(s3d.at(chan, x=-260, z=560, ry=90))

        # Glowing plasma core inside channel
        plasma_core = s3d.material(s3d.cylinder("plasma_core", 140, 480), *PLASMA)
        parts.append(s3d.at(plasma_core, x=-240, z=560, ry=90))

        # Twin electromagnet yokes flanking the channel
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"yoke_base_{sy}", 680, 120, 120), *RED_YOKE), y=sy, z=416))
            parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_{sy}", 120, 120, 384), *RED_YOKE), x=-280, y=sy, z=536))
            parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_f_{sy}", 120, 120, 384), *RED_YOKE), x=280, y=sy, z=536))
            parts.append(s3d.at(s3d.material(s3d.box(f"yoke_top_{sy}", 680, 120, 80), *RED_YOKE), y=sy, z=920 - 80))

    return s3d.assembly("fusion_mhd_plasma_duct", *parts)
