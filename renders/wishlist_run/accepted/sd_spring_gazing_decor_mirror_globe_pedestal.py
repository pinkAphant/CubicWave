"""Spring garden mirrored gazing-ball pedestal with fluted concrete column and moss ring."""
import sand3d as s3d

CONCRETE = ("concrete", "#EAE4DC")
MOSS = ("moss", "#528438")
CHROME = ("chrome", "#9CE2F4")


def build():
    parts = []
    with s3d.facets(10):
        # Fluted concrete classical column seated at z=0
        base_plinth = s3d.at(
            s3d.material(s3d.cylinder("column_base_plinth", 420, 60), *CONCRETE),
            z=0,
        )
        moss_ring = s3d.at(
            s3d.material(s3d.cylinder("moss_base_ring", 340, 50), *MOSS),
            z=60,
        )
        column_shaft = s3d.at(
            s3d.material(s3d.cylinder("fluted_column_shaft", 220, 620), *CONCRETE),
            z=110,
        )
        capital = s3d.at(
            s3d.material(s3d.cylinder("column_capital", 300, 50), *CONCRETE),
            z=730,
        )
        # 280 mm reflective chrome turquoise gazing globe (z=780..960)
        globe = s3d.at(
            s3d.material(s3d.sphere("gazing_globe", 280), *CHROME),
            z=780,
        )
        parts.extend([base_plinth, moss_ring, column_shaft, capital, globe])

    return s3d.assembly("sd_spring_gazing_decor_mirror_globe_pedestal", *parts)
