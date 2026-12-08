"""Rolling pneumatic mechanic stool with five-caster tool tray base."""
import sand3d as s3d

STEEL = ("steel", "#282C30")
CHROME = ("chrome", "#CFD6DC")
LEATHER = ("leather", "#C82824")
RUBBER = ("rubber", "#1E2024")

WIDTH = 420
DEPTH = 420
HEIGHT = 480


def build():
    parts = []
    with s3d.facets(8):
        # 5-caster star base at z=0..24
        for i in range(5):
            caster = s3d.at(
                s3d.material(s3d.cylinder(f"caster_{i}", 44, 24), *RUBBER),
                x=0,
                y=-188,
                z=0,
                rz=i * 72,
            )
            parts.append(caster)

        tray = s3d.at(s3d.material(s3d.cylinder("tool_tray", 260, 24), *STEEL), z=24)
        parts.append(tray)

        # Chrome gas cylinder
        cylinder = s3d.at(s3d.material(s3d.cylinder("gas_cylinder", 64, 310), *CHROME), z=48)
        parts.append(cylinder)

        # Leather padded round seat (z=358..480)
        seat = s3d.at(s3d.material(s3d.cylinder("leather_seat", WIDTH, 122), *LEATHER), z=358)
        parts.append(seat)

    return s3d.assembly("bench_pneumatic_creeper_stool", *parts)
