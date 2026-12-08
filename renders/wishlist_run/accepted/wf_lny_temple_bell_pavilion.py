"""Wooden temple bell pavilion with flared pagoda roof and cast brass bell."""
import sand3d as s3d

OAK = ("oak", "#5E3722")
BRASS = ("brass", "#8C6D3B")
ROOF_TILE = ("ceramic", "#3A3F48")

WIDTH = 1350
DEPTH = 1350
HEIGHT = 2350


def build():
    parts = []
    # Four oak corner columns (1350 x 1350 footprint)
    for idx, (cx, cy) in enumerate(((-600, -600), (600, -600), (-600, 600), (600, 600))):
        col = s3d.at(
            s3d.material(s3d.box(f"pavilion_column_{idx}", 150, 150, 1550), *OAK),
            x=cx,
            y=cy,
            z=0,
        )
        parts.append(col)

    # Cross beams connecting columns at z=1550..1650
    beam_f = s3d.at(s3d.material(s3d.box("pavilion_beam_f", 1350, 120, 100), *OAK), y=-600, z=1550)
    beam_b = s3d.at(s3d.material(s3d.box("pavilion_beam_b", 1350, 120, 100), *OAK), y=600, z=1550)
    beam_l = s3d.at(s3d.material(s3d.box("pavilion_beam_l", 120, 1350, 100), *OAK), x=-600, z=1550)
    beam_r = s3d.at(s3d.material(s3d.box("pavilion_beam_r", 120, 1350, 100), *OAK), x=600, z=1550)
    parts.extend([beam_f, beam_b, beam_l, beam_r])

    # Flared pagoda roof (z=1650..2350)
    with s3d.facets(8):
        roof_eave = s3d.at(
            s3d.material(s3d.cone("pagoda_roof_eave", 1350, 220, d2=960), *ROOF_TILE),
            z=1650,
        )
        roof_crown = s3d.at(
            s3d.material(s3d.cone("pagoda_roof_crown", 960, 480, d2=120), *ROOF_TILE),
            z=1870,
        )
        roof_finial = s3d.at(
            s3d.material(s3d.sphere("pagoda_roof_finial", 120), *BRASS),
            z=2230,
        )
        parts.extend([roof_eave, roof_crown, roof_finial])

    # Suspended 520 mm cast brass temple bell (z=1050..1650)
    with s3d.facets(8):
        bell_crown = s3d.at(
            s3d.material(s3d.cone("temple_bell_crown", 320, 180, d2=520), *BRASS),
            z=1050,
        )
        bell_body = s3d.at(
            s3d.material(s3d.cylinder("temple_bell_body", 520, 280), *BRASS),
            z=1230,
        )
        bell_clapper = s3d.at(
            s3d.material(s3d.sphere("temple_bell_clapper", 90), *BRASS),
            z=1010,
        )
        parts.extend([bell_crown, bell_body, bell_clapper])

    return s3d.assembly("wf_lny_temple_bell_pavilion", *parts)
