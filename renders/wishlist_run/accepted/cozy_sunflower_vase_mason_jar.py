"""Blue tinted mason jar vase holding three bright sunflowers."""
import sand3d as s3d

GLASS = ("glass", "#8CE0FF")
WATER = ("water", "#D8F2FA")
LEAF = ("leaf", "#248A3E")
BARK = ("bark", "#4A2E1B")
PETAL = ("plastic", "#FFCA3A")

JW, JD, JH = 150, 150, 160


def build():
    parts = []
    with s3d.facets(8):
        # Hollowed glass mason jar vase at z=0
        jar_outer = s3d.at(s3d.cylinder("mason_jar_outer", JW, JH), z=0)
        jar_cav = s3d.at(s3d.cylinder("mason_jar_cav", JW - 24, JH - 16), z=12)
        parts.append(s3d.material(s3d.cut(jar_outer, jar_cav), *GLASS))

        # Water fill inside jar
        water = s3d.at(s3d.cylinder("jar_water_fill", JW - 28, 96), z=12)
        parts.append(s3d.material(water, *WATER))

        # Three sunflowers: tall center, shorter left, medium right
        flowers = [
            (0, 0, 360, 1.0),
            (-48, 18, 310, 0.82),
            (46, -16, 330, 0.88),
        ]
        for idx, (fx, fy, top_z, scale) in enumerate(flowers):
            stem_h = top_z - 120
            stem = s3d.at(
                s3d.material(s3d.cylinder(f"sunflower_stem_{idx}", 12, stem_h), *LEAF),
                x=fx,
                y=fy,
                z=12,
            )
            parts.append(stem)

            with s3d.facets(6):
                disk = s3d.at(
                    s3d.material(s3d.cylinder(f"sunflower_disk_{idx}", int(48 * scale), 18), *BARK),
                    x=fx,
                    y=fy,
                    z=top_z - 18,
                )
                parts.append(disk)

            for p_idx in range(6):
                import math
                ang = p_idx * 60
                rad = int(34 * scale)
                pw = int(26 * scale)
                ph = int(14 * scale)
                pd = int(14 * scale)
                px = fx + round(rad * math.cos(math.radians(ang)))
                py = fy + round(rad * math.sin(math.radians(ang)))
                petal = s3d.at(
                    s3d.material(s3d.box(f"sunflower_petal_{idx}_{p_idx}", pw, pd, ph), *PETAL),
                    x=px,
                    y=py,
                    z=top_z - 14,
                    rz=ang,
                )
                parts.append(petal)

    return s3d.assembly("cozy_sunflower_vase_mason_jar", *parts)
