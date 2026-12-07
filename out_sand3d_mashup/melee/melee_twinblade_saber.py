"""Twinblade Bright Saber (2H Mashup) — double-ended machined staff hilt with dual emitter shrouds and opposing crimson plasma blades, ~2140 mm tall, seated at z=0."""
import sand3d as s3d

DARK_STEEL = ("steel", "#2A3038")
CHROME = ("chrome", "#C8D0D6")
WRAP = ("rubber", "#12151A")
CORE_LIGHT = ("light", "#FFF0F4")
CRIMSON_GLOW = ("glass", "#FF244C")


def build():
    parts = []
    blade_len = 840.0
    blade_r = 14.0
    core_r = 7.5
    hilt_len = 420.0
    hilt_r = 20.0

    with s3d.facets(12):
        # Lower crimson plasma blade pointing -Z (seated at z=0)
        z_bot_tip = 0.0
        bot_glow_tip = s3d.material(
            s3d.dome("lower_glow_tip", blade_r * 2.0, blade_r),
            *CRIMSON_GLOW,
            opacity=0.40,
            emission=3.0,
        )
        parts.append(s3d.at(bot_glow_tip, z=z_bot_tip + blade_r, rx=180.0))

        bot_core_tip = s3d.material(
            s3d.dome("lower_core_tip", core_r * 2.0, blade_r * 0.8),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(bot_core_tip, z=z_bot_tip + blade_r, rx=180.0))

        bot_core = s3d.material(
            s3d.cylinder("lower_saber_core", core_r * 2.0, blade_len - blade_r),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(bot_core, z=blade_r))

        bot_glow = s3d.material(
            s3d.cylinder("lower_saber_glow", blade_r * 2.0, blade_len - blade_r),
            *CRIMSON_GLOW,
            opacity=0.40,
            emission=3.0,
        )
        parts.append(s3d.at(bot_glow, z=blade_r))

        # Lower emitter crown + shroud
        z_bot_emit = blade_len - 8.0
        bot_emit = s3d.material(s3d.cone("lower_emitter", hilt_r * 2.7, 50.0, d2=hilt_r * 2.2), *CHROME)
        parts.append(s3d.at(bot_emit, z=z_bot_emit))

        bot_shroud = s3d.material(s3d.cone("lower_guard_disk", 64.0, 22.0, d2=58.0), *DARK_STEEL)
        parts.append(s3d.at(bot_shroud, z=z_bot_emit + 48.0))

        # Central double-length machined staff hilt
        z_hilt = z_bot_emit + 68.0
        hilt_core = s3d.material(s3d.cylinder("staff_hilt_core", hilt_r * 2.0, hilt_len), *DARK_STEEL)
        parts.append(s3d.at(hilt_core, z=z_hilt))

        # Central coupler ring
        coupler = s3d.material(s3d.cylinder("hilt_center_coupler", hilt_r * 2.36, 36.0), *CHROME)
        parts.append(s3d.at(coupler, z=z_hilt + hilt_len * 0.5 - 18.0))

        # Ribbed grips on both halves of the staff hilt
        for half_idx, base_off in enumerate((26.0, hilt_len * 0.5 + 34.0)):
            for i in range(6):
                rib = s3d.material(s3d.cylinder(f"hilt_rib_{half_idx}_{i}", hilt_r * 2.22, 10.0), *WRAP)
                parts.append(s3d.at(rib, z=z_hilt + base_off + i * 26.0))

        # Twin activation switch plates
        for idx, z_sw in enumerate((z_hilt + hilt_len * 0.32, z_hilt + hilt_len * 0.68)):
            sw = s3d.material(s3d.box(f"activation_switch_{idx}", 16.0, 12.0, 34.0), *CHROME)
            parts.append(s3d.at(sw, y=hilt_r + 3.0, z=z_sw - 17.0))

        # Upper guard shroud + emitter crown
        z_top_shroud = z_hilt + hilt_len
        top_shroud = s3d.material(s3d.cone("upper_guard_disk", 58.0, 22.0, d2=64.0), *DARK_STEEL)
        parts.append(s3d.at(top_shroud, z=z_top_shroud))

        top_emit = s3d.material(s3d.cone("upper_emitter", hilt_r * 2.2, 50.0, d2=hilt_r * 2.7), *CHROME)
        parts.append(s3d.at(top_emit, z=z_top_shroud + 20.0))

        # Upper crimson plasma blade (+Z)
        z_top_blade = z_top_shroud + 62.0
        top_core = s3d.material(
            s3d.cylinder("upper_saber_core", core_r * 2.0, blade_len - blade_r),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(top_core, z=z_top_blade))

        top_glow = s3d.material(
            s3d.cylinder("upper_saber_glow", blade_r * 2.0, blade_len - blade_r),
            *CRIMSON_GLOW,
            opacity=0.40,
            emission=3.0,
        )
        parts.append(s3d.at(top_glow, z=z_top_blade))

        top_core_tip = s3d.material(
            s3d.dome("upper_core_tip", core_r * 2.0, blade_r * 0.8),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(top_core_tip, z=z_top_blade + blade_len - blade_r))

        top_glow_tip = s3d.material(
            s3d.dome("upper_glow_tip", blade_r * 2.0, blade_r),
            *CRIMSON_GLOW,
            opacity=0.40,
            emission=3.0,
        )
        parts.append(s3d.at(top_glow_tip, z=z_top_blade + blade_len - blade_r))

    asm = s3d.assembly("melee_twinblade_saber", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
