"""Carved walnut ski-slope incense boat with angled pine stick and glowing ember."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
PINE = ("pine", "#D8B47C")
EMBER = ("light", "#FF641A")


def build():
    # Carved walnut ski-slope boat seated at z=0 (250 x 42 x 24 mm)
    boat = s3d.at(
        s3d.material(s3d.box("walnut_ski_boat", 250, 42, 24), *WALNUT),
        z=0,
    )
    # Angled pine incense stick seated in boat
    stick = s3d.at(
        s3d.material(s3d.box("pine_incense_stick", 220, 10, 10), *PINE),
        x=10,
        z=14,
        ry=-6,
    )
    # Glowing ember tip at the high end
    ember = s3d.at(
        s3d.material(s3d.box("ember_tip", 14, 12, 12), *EMBER),
        x=118,
        z=22,
    )
    return s3d.assembly("incense_ski_boat_wood", boat, stick, ember)
