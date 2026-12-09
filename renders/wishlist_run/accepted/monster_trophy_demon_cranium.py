"""Demon Horned Cranium Trophy 720x520x820 mm seated at z=0."""
import sand3d as s3d

ROCK = ("rock", "#2E2428")
BONE = ("plastic", "#C89890")
EYE = ("light", "#FF3828")


def build():
    parts = []
    with s3d.facets(8):
        # Charred rock pedestal seated at z=0
        ped_base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 420, 80), *ROCK), z=0)
        ped_col = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 260, 220), *ROCK), z=80)
        ped_cap = s3d.at(s3d.material(s3d.cylinder("pedestal_cap", 360, 60), *ROCK), z=300)
        parts.extend([ped_base, ped_col, ped_cap])

        # Crimson-stained demon skull cranium + jaw
        cranium = s3d.at(s3d.material(s3d.sphere("demon_cranium", 320), *BONE), z=360)
        jaw = s3d.at(s3d.material(s3d.box("demon_jaw", 220, 180, 110), *BONE), y=-60, z=340)
        parts.extend([cranium, jaw])

        # Wide-horned curved demon horns reaching z=820
        for side, sx in [("left", -1), ("right", 1)]:
            horn_base = s3d.at(
                s3d.material(s3d.cone(f"horn_base_{side}", 90, 260, d2=50), *BONE),
                x=sx * 130, y=20, z=540, ry=sx * 28,
            )
            horn_tip = s3d.at(
                s3d.material(s3d.cone(f"horn_tip_{side}", 50, 180, d2=10), *BONE),
                x=sx * 230, y=20, z=640, ry=sx * 55,
            )
            parts.extend([horn_base, horn_tip])

        # Glowing red eyes
        for side, sx in [("left", -1), ("right", 1)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"eye_{side}", 56), *EYE),
                x=sx * 70, y=-130, z=480,
            )
            parts.append(eye)

    return s3d.assembly("monster_trophy_demon_cranium", *parts)
