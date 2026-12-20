"""Festival bratwurst circular swing-grill booth with chain-hung grate over coals."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
STEEL = ("brushed_steel", "#B8C0C8")
IRON = ("steel", "#3A3F45")
EMBER = ("light", "#FF5A18")


def build():
    parts = []
    # Four pine corner posts (60 x 60 x 2080 at z=0)
    for sx in (-695, 695):
        for sy in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 2080), *PINE), x=sx, y=sy, z=0))

    # Lower timber counter apron (1450 x 820 x 60 at z=860)
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 1450, 820, 60), *PINE), x=0, y=0, z=860))

    # Upper canopy roof (1450 x 820 x 70 at z=2080)
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1450, 820, 70), *PINE), x=0, y=0, z=2080))

    # Central iron brazier hearth (420 x 420 x 220 at z=920)
    parts.append(s3d.at(s3d.material(s3d.box("brazier_hearth", 420, 420, 220), *IRON), x=0, y=0, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("ember_coals", 360, 360, 40), *EMBER), x=0, y=0, z=1140))

    # Circular brushed-steel grill grate (d=680, h=24 at z=1320)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("grill_grate", 680, 24), *STEEL), x=0, y=0, z=1320))

    # Four hanging chains (16 x 16 x 736 at z=1344)
    for sx in (-220, 220):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"chain_{sx}_{sy}", 16, 16, 736), *IRON), x=sx, y=sy, z=1344))

    return s3d.assembly("wf_euro_bratwurst_grill_stand", *parts)
