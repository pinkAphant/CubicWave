"""Festival bratwurst circular swing-grill booth with chain-hung grate over coals."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
STEEL = ("brushed_steel", "#B8C0C8")
EMBER = ("light", "#FF5A24")
IRON = ("steel", "#3A3F45")


def build():
    parts = []
    # Four corner timber posts (100 x 100 x 2050)
    for sx in (-625, 625):
        for sy in (-310, 310):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 100, 100, 2050), *PINE), x=sx, y=sy, z=0))

    # Lower timber counter apron & upper canopy roof
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 1350, 720, 860), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1450, 820, 44), *PINE), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1450, 820, 100), *PINE), z=2050))

    # Central coal brazier + glowing embers + circular grill grate suspended by 4 chains
    parts.append(s3d.at(s3d.material(s3d.box("coal_brazier", 420, 420, 180), *IRON), z=904))
    parts.append(s3d.at(s3d.material(s3d.box("coal_embers", 360, 360, 40), *EMBER), z=1084))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("grill_grate_ring", 460, 24), *STEEL), z=1420))
    for cx, cy in ((-180, -180), (180, -180), (-180, 180), (180, 180)):
        parts.append(s3d.at(s3d.material(s3d.box(f"chain_{cx}_{cy}", 16, 16, 630), *STEEL), x=cx, y=cy, z=1420))

    return s3d.assembly("wf_euro_bratwurst_grill_stand", *parts)
