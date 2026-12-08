"""Rolling Bavarian alpine chalet parade float with timber frame, flower boxes, and pitched shingle roof."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
PINE = ("pine", "#C89B62")
SHINGLE = ("walnut", "#4A3222")
GERANIUM = ("leaf", "#D42626")
GRASS = ("grass", "#4E8A3A")
IRON = ("steel", "#34383E")


def build():
    parts = []
    # Four cast-iron wheels seated at z=0
    with s3d.facets(10):
        for wx in (-1050, 1050):
            for wy in (-560, 560):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"float_wheel_{wx}_{wy}", 220, 80), *IRON),
                    x=wx,
                    y=wy,
                    z=110,
                    rx=90,
                )
                parts.append(wheel)

    # Oak timber-framed cottage base (2900 x 1140 x 1150)
    base_deck = s3d.at(s3d.material(s3d.box("oak_base_deck", 2900, 1140, 120), *OAK), z=110)
    cottage = s3d.at(s3d.material(s3d.box("chalet_cottage", 2700, 960, 1030), *PINE), z=230)
    parts.extend([base_deck, cottage])

    # Front flower boxes with geraniums
    for bx in (-850, 850):
        box = s3d.at(s3d.material(s3d.box(f"flower_box_{bx}", 520, 140, 180), *OAK), x=bx, y=-540, z=680)
        flowers = s3d.at(s3d.material(s3d.box(f"geraniums_{bx}", 460, 110, 120), *GERANIUM), x=bx, y=-540, z=860)
        parts.extend([box, flowers])

    # Pitched shingle roof (z=1260..2450)
    roof = s3d.at(s3d.material(s3d.wedge("chalet_shingle_roof", 2900, 1140, 1190, top=120), *SHINGLE), z=1260)
    parts.append(roof)

    # Hinged front awning overhang
    awning = s3d.at(s3d.material(s3d.box("chalet_awning", 2600, 320, 60), *SHINGLE), y=-620, z=1180)
    parts.append(s3d.joint("awning_hinge", awning, on=s3d.bbox(cottage, "-Y+Z"), kind="revolute", axis="X", range=(0, 55)))

    return s3d.assembly("wf_euro_alpine_chalet_float", *parts)
