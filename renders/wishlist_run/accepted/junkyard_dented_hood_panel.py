"""Salvaged weathered car hood panel with underside X-bracing ribs and rusted patch."""
import sand3d as s3d

HOOD_PAINT = ("painted_metal", "#5A6E54")
RUST = ("steel", "#704228")
RIB_DARK = ("painted_metal", "#42523E")


def build():
    parts = []
    # Main stamped hood shell (1440 x 1320 x 140 at z=40)
    hood_shell = s3d.at(
        s3d.material(s3d.box("hood_shell", 1440, 1320, 140), *HOOD_PAINT),
        z=40,
    )
    parts.append(hood_shell)

    # Underside X-bracing ribs (z=0..40)
    rib_x = s3d.at(
        s3d.material(s3d.box("hood_rib_x", 1280, 44, 40), *RIB_DARK),
        z=0,
        rz=38,
    )
    rib_y = s3d.at(
        s3d.material(s3d.box("hood_rib_y", 44, 1160, 40), *RIB_DARK),
        z=0,
        rz=-38,
    )
    parts.extend([rib_x, rib_y])

    # Rusted corner patch on top
    rust_patch = s3d.at(
        s3d.material(s3d.box("rust_patch", 340, 280, 16), *RUST),
        x=480,
        y=-460,
        z=164,
    )
    parts.append(rust_patch)

    return s3d.assembly("junkyard_dented_hood_panel", *parts)
