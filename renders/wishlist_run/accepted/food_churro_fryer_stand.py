"""Carnival churro and cinnamon-sugar street stand with fryer, warming case, and awning."""
import sand3d as s3d

ORANGE = ("painted_metal", "#EE5A24")
STEEL = ("steel", "#D0D6DC")
GLASS = ("glass", "#E6F4FA")
OAK = ("oak", "#B5733A")
CREAM = ("painted_metal", "#F4E3B5")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # Four rubber wheels at z=0..140
    with s3d.facets(8):
        for wx in (-580, 580):
            for wy in (-280, 280):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 140, 48), *RUBBER), x=wx, y=wy, z=70, rx=90))

    # Painted metal counter cart body (1350 x 620 x 860 at z=140..1000)
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1350, 620, 860), *ORANGE), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1390, 660, 40), *CREAM), z=1000))

    # Steel deep-fryer basin on left counter
    parts.append(s3d.at(s3d.material(s3d.box("fryer_basin", 340, 420, 160), *STEEL), x=-440, z=1040))

    # Glass warming case on right counter stacked with oak churros
    parts.append(s3d.at(s3d.material(s3d.box("warming_case", 420, 360, 280), *GLASS), x=360, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("churro_tray", 360, 280, 30), *OAK), x=360, z=1060))

    # Striped awning canopy at z=1760..2080
    parts.append(s3d.at(s3d.material(s3d.box("awning_roof", 1390, 740, 120), *ORANGE), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("awning_valance", 1390, 30, 140), *CREAM), y=-370, z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("awning_post_l", 40, 40, 920), *STEEL), x=-655, y=-290, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("awning_post_r", 40, 40, 920), *STEEL), x=655, y=-290, z=1040))

    return s3d.assembly("food_churro_fryer_stand", *parts)
