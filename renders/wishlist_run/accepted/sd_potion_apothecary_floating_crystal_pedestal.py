"""Arcane scrying crystal pedestal with glowing violet orb."""
import sand3d as s3d

ROCK_MAT = ('rock', '#4A4E52')
BRASS_MAT = ('brass', '#C4963A')
ORBS = [
    ('light', '#A64DFF'),
    ('light', '#42D8FF'),
    ('light', '#FF42A8'),
    ('light', '#42FF88'),
    ('light', '#FFAA2B'),
]


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder('octagonal_plinth', 480, 120), *ROCK_MAT), z=0)
        column = s3d.at(s3d.material(s3d.cylinder('pedestal_column', 220, 680), *ROCK_MAT), z=120)
        capital = s3d.at(s3d.material(s3d.cylinder('pedestal_capital', 340, 80), *ROCK_MAT), z=800)
        parts.extend([plinth, column, capital])

    with s3d.facets(6):
        cradle = s3d.at(s3d.material(s3d.cylinder('brass_cradle', 260, 60), *BRASS_MAT), z=880)
        orb = s3d.at(s3d.material(s3d.sphere('arcane_crystal_orb', 320), *ORBS[0]), z=940)
        parts.extend([cradle, orb])

    return s3d.assembly('sd_potion_apothecary_floating_crystal_pedestal', *parts)
