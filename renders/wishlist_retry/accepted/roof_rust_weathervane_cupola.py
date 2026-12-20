"""Rooftop industrial rusted_ind weathervane cupola seated at z=0."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
IRON = ("steel", "#2B2D30")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal base plinth at z=0..120
        plinth = s3d.at(s3d.material(s3d.cylinder("cupola_plinth", 900, 120), *SLATE), z=0)
        parts.append(plinth)

        # 8 corner posts (z=120..720)
        for i in range(8):
            px = int(round(340 * __import__("math").cos(i * 2 * 3.14159 / 8)))
            py = int(round(340 * __import__("math").sin(i * 2 * 3.14159 / 8)))
            post = s3d.at(s3d.material(s3d.box(f"cupola_post_{i}", 56, 56, 600), *RUST), x=px, y=py, z=120)
            parts.append(post)

        # Octagonal roof eaves & spire (z=720..1300)
        eaves = s3d.at(s3d.material(s3d.cylinder("cupola_eaves", 900, 60), *SLATE), z=720)
        roof = s3d.at(s3d.material(s3d.cone("cupola_roof", 880, 420, d2=40), *RUST), z=780)
        parts.extend([eaves, roof])

        # Vertical weathervane mast (z=1200..1850)
        with s3d.facets(6):
            mast = s3d.at(s3d.material(s3d.cylinder("vane_mast", 32, 650), *IRON), z=1200)
            parts.append(mast)

        # Directional N/S/E/W arms & arrow
        arm_x = s3d.at(s3d.material(s3d.box("vane_cross_x", 420, 20, 20), *IRON), z=1560)
        arm_y = s3d.at(s3d.material(s3d.box("vane_cross_y", 20, 420, 20), *IRON), z=1560)
        arrow = s3d.at(s3d.material(s3d.box("vane_arrow", 360, 20, 40), *RUST), z=1740)
        parts.extend([arm_x, arm_y, arrow])

    return s3d.assembly("roof_rust_weathervane_cupola", *parts)
