"""Captain's Treasure Chart Table 1380x920x880 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#644026")
PARCH = ("fabric", "#e8dec8")
BRASS = ("brass", "#d4a843")
STEEL = ("steel", "#b8c0c8")


def build():
    parts = []
    # Four sea-chest style oak legs at z=0..740
    for lx in (-620, 620):
        for ly in (-390, 390):
            parts.append(s3d.at(s3d.material(s3d.box(f"chest_leg_{lx}_{ly}", 72, 72, 740), *OAK), x=lx, y=ly, z=0))

    # Carved oak table apron & top slab (z=740..800)
    apron_f = s3d.at(s3d.material(s3d.box("apron_front", 1240, 36, 90), *OAK), y=-420, z=650)
    apron_b = s3d.at(s3d.material(s3d.box("apron_back", 1240, 36, 90), *OAK), y=420, z=650)
    apron_l = s3d.at(s3d.material(s3d.box("apron_left", 36, 840, 90), *OAK), x=-620, z=650)
    apron_r = s3d.at(s3d.material(s3d.box("apron_right", 36, 840, 90), *OAK), x=620, z=650)
    top = s3d.at(s3d.material(s3d.box("table_top", 1380, 920, 60), *OAK), z=740)
    parts.extend([apron_f, apron_b, apron_l, apron_r, top])

    # Unrolled parchment sea chart on top (z=800..812)
    chart = s3d.at(s3d.material(s3d.box("sea_chart", 860, 560, 12), *PARCH), x=-60, y=-20, z=800)
    parts.append(chart)

    # Brass dividers & dagger on chart
    div_base = s3d.at(s3d.material(s3d.box("dividers_base", 140, 90, 14), *BRASS), x=280, y=140, z=812)
    div_arm1 = s3d.at(s3d.material(s3d.box("divider_arm_1", 16, 16, 54), *BRASS), x=240, y=140, z=826, ry=-24)
    div_arm2 = s3d.at(s3d.material(s3d.box("divider_arm_2", 16, 16, 54), *BRASS), x=320, y=140, z=826, ry=24)
    dagger_hilt = s3d.at(s3d.material(s3d.box("dagger_hilt", 32, 110, 24), *OAK), x=-280, y=-120, z=812, rz=34)
    dagger_blade = s3d.at(s3d.material(s3d.box("dagger_blade", 24, 220, 10), *STEEL), x=-210, y=-20, z=812, rz=34)
    parts.extend([div_base, div_arm1, div_arm2, dagger_hilt, dagger_blade])

    return s3d.assembly("pirate_chart_map_table", *parts)
