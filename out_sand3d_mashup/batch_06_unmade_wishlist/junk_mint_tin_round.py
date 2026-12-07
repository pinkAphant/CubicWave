"""Round pocket mint tin with blue lid and spilled peppermint tablets (70x70x22 mm)."""
import sand3d as s3d

SILVER = ("aluminium", "#D0D6DC")
BLUE = ("painted_metal", "#2159A8")
MINT = ("snow", "#F6FAF8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("round_tin_base", 68, 16), *SILVER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("round_tin_lid", 70, 6), *BLUE), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mint_tab_1", 12, 4), *MINT), x=46, y=-10, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mint_tab_2", 12, 4), *MINT), x=44, y=12, z=0))
    return s3d.assembly("junk_mint_tin_round", *parts)
