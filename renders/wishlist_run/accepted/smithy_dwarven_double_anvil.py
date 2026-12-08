"""Dwarven Double-Horn Forge Anvil 920x520x860 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#52565C')
STEEL_MAT = ('steel', '#464C54')
BRASS_MAT = ('brass', '#D8A84E')


def build():
    parts = []
    # Chamfered rock pedestal seated at z=0
    ped_base = s3d.at(s3d.material(s3d.box("pedestal_base", 560, 420, 120), *ROCK_MAT), z=0)
    ped_col = s3d.at(s3d.material(s3d.box("pedestal_column", 420, 320, 460), *ROCK_MAT), z=120)
    ped_cap = s3d.at(s3d.material(s3d.box("pedestal_cap", 520, 380, 80), *ROCK_MAT), z=580)
    parts.extend([ped_base, ped_col, ped_cap])

    # Symmetrical twin-horn steel anvil (z=660..860)
    anvil_body = s3d.at(s3d.material(s3d.box("anvil_body", 420, 220, 140), *STEEL_MAT), z=660)
    anvil_face = s3d.at(s3d.material(s3d.box("anvil_face", 480, 260, 60), *STEEL_MAT), z=800)
    parts.extend([anvil_body, anvil_face])

    with s3d.facets(8):
        for side, hx in [("left", -340), ("right", 340)]:
            horn = s3d.at(
                s3d.material(s3d.cone(f"anvil_horn_{side}", 160, 240, d2=24), *STEEL_MAT),
                x=hx, z=830, ry=90 if hx < 0 else -90,
            )
            parts.append(horn)

        # Brass rune inlays on pedestal front
        for i, rx in enumerate((-120, 0, 120)):
            rune = s3d.at(
                s3d.material(s3d.box(f"rune_inlay_{i}", 44, 16, 120), *BRASS_MAT),
                x=rx, y=-164, z=320,
            )
            parts.append(rune)

    return s3d.assembly("smithy_dwarven_double_anvil", *parts)
