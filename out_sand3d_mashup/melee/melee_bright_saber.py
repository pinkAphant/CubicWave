"""Bright Saber (1H) — machined dark-steel ribbed plasma hilt with disk shroud and glowing cyan energy blade ported from threejs-khr-melee, ~1245 mm tall, seated at z=0."""
import sand3d as s3d

DARK_STEEL = ("steel", "#3F4B59")
CHROME = ("chrome", "#C8D0D6")
WRAP = ("rubber", "#111820")
CORE_LIGHT = ("light", "#F4FBFF")
SABER_GLOW = ("glass", "#55E6F5")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['bright_saber'])
    grip_len = 240.0
    grip_r = 19.0
    grip_ribs = 8
    guard_w = 65.0
    guard_h = 25.0
    blade_len = 920.0
    blade_w = 65.0

    with s3d.facets(12):
        # Machined pommel butt cap seated at z=0
        butt = s3d.material(
            s3d.cone("pommel_butt_cap", grip_r * 1.84, 12.0, d2=grip_r * 2.14),
            *CHROME,
        )
        parts.append(s3d.at(butt, z=0.0))

        # Machined dark-steel ribbed hilt
        z_grip_bot = 10.0
        hilt = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *DARK_STEEL,
        )
        parts.append(s3d.at(hilt, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 9.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.5))

        # Activation clamp box on hilt side
        clamp = s3d.material(s3d.box("saber_activation_box", 18.0, 14.0, 44.0), *CHROME)
        parts.append(s3d.at(clamp, y=grip_r + 4.0, z=z_grip_bot + grip_len * 0.62))

        # Disk guard shroud
        z_guard = z_grip_bot + grip_len
        guard_disk = s3d.material(
            s3d.cone("guard_disk", guard_w * 0.90, guard_h, d2=guard_w),
            *DARK_STEEL,
        )
        parts.append(s3d.at(guard_disk, z=z_guard))

        # Flared emitter crown
        z_emitter = z_guard + guard_h
        emitter = s3d.material(
            s3d.cone("saber_emitter", grip_r * 2.30, 55.0, d2=grip_r * 2.70),
            *CHROME,
        )
        parts.append(s3d.at(emitter, z=z_emitter))

        # Glowing cyan plasma blade: bright white core + translucent cyan aura + rounded tip dome
        z_blade = z_emitter + 48.0
        radius = max(8.0, blade_w * 0.22)
        core_r = radius * 0.55

        core = s3d.material(
            s3d.cylinder("saber_core", core_r * 2.0, blade_len - radius),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(core, z=z_blade))

        core_tip = s3d.material(
            s3d.dome("saber_core_tip", core_r * 2.0, radius * 0.8),
            *CORE_LIGHT,
            emission=6.0,
        )
        parts.append(s3d.at(core_tip, z=z_blade + blade_len - radius))

        glow = s3d.material(
            s3d.cylinder("saber_glow", radius * 2.0, blade_len - radius),
            *SABER_GLOW,
            opacity=0.38,
            emission=2.5,
        )
        parts.append(s3d.at(glow, z=z_blade))

        glow_tip = s3d.material(
            s3d.dome("saber_glow_tip", radius * 2.0, radius),
            *SABER_GLOW,
            opacity=0.38,
            emission=2.5,
        )
        parts.append(s3d.at(glow_tip, z=z_blade + blade_len - radius))

    asm = s3d.assembly("melee_bright_saber", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
