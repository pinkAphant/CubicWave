"""Mossy Standing Menhir with carved spiral groove and earth mound."""
import sand3d as s3d

ROCK_MAT = ('rock', '#7A7870')
MOSS_MAT = ('moss', '#467236')
SOIL_MAT = ('soil', '#524232')


def build():
    parts = []
    with s3d.facets(6):
        # Earth mound collar seated at z=0
        mound = s3d.at(s3d.cone("earth_mound_collar", 960, 180, d2=520), z=0)
        parts.append(s3d.material(mound, *SOIL_MAT))

        # Irregular leaning menhir slab (z=120..2200)
        menhir = s3d.at(
            s3d.material(s3d.chamfer(s3d.box("standing_menhir", 560, 380, 2080), 48), *ROCK_MAT),
            x=0,
            y=0,
            z=120,
            ry=4,
        )
        parts.append(menhir)

        # Carved spiral groove ribs on front face
        for idx, gz in enumerate((620, 1040, 1460)):
            groove = s3d.at(
                s3d.material(s3d.box(f"spiral_groove_{idx}", 340, 24, 26), *SOIL_MAT),
                x=-20,
                y=-194,
                z=gz,
                ry=-12,
            )
            parts.append(groove)

        # Moss patches
        for idx, (mx, my, mz) in enumerate(((-160, -140, 180), (140, 120, 960), (-120, 140, 1640))):
            moss = s3d.at(
                s3d.material(s3d.box(f"moss_patch_{idx}", 220, 160, 140), *MOSS_MAT),
                x=mx,
                y=my,
                z=mz,
            )
            parts.append(moss)

    return s3d.assembly("rpg_obelisk_standing_menhir", *parts)
