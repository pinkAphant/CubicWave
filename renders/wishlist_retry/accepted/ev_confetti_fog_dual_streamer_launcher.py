"""Twin-barrel angled electric streamer cannon array on tilt yoke."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#22262E")
STEEL = ("steel", "#454B52")
NEON = ("light", "#FFE45E")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    # Base plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("yoke_base_plate", 280, 280, 24), *STEEL), z=0)
    parts.append(base_plate)

    # Twin vertical tilt yoke arms
    for side, sx in [("left", -110), ("right", 110)]:
        arm = s3d.at(s3d.material(s3d.box(f"yoke_arm_{side}", 28, 60, 220), *STEEL), x=sx, z=24)
        parts.append(arm)

    # Central pivot block
    pivot = s3d.at(s3d.material(s3d.box("tilt_pivot_block", 220, 90, 90), *DARK_METAL), z=230)
    parts.append(pivot)

    # Twin angled streamer cannon barrels (z=250..920)
    for side, sx in [("left", -70), ("right", 70)]:
        with s3d.facets(12):
            barrel = s3d.at(
                s3d.material(s3d.cylinder(f"streamer_barrel_{side}", 96, 620), *DARK_METAL),
                x=sx, y=0, z=280,
            )
            muzzle = s3d.at(
                s3d.material(s3d.cylinder(f"muzzle_ring_{side}", 110, 44), *NEON),
                x=sx, y=0, z=876,
            )
            parts.extend([barrel, muzzle])

    return s3d.assembly("ev_confetti_fog_dual_streamer_launcher", *parts)
