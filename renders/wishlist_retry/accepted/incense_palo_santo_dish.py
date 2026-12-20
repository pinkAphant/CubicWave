"""Minimalist ceramic Palo Santo holder dish with raised center cradle and charred stick."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D8CFC0")
BARK = ("bark", "#6E4A2E")
EMBER = ("light", "#FF6B1A")


def build():
    with s3d.facets(12):
        # Hollowed ceramic dish (124 mm dia, 24 mm tall)
        dish_outer = s3d.cylinder("holder_dish_outer", 124, 24)
        dish_cut = s3d.at(s3d.cylinder("holder_dish_cut", 104, 18), z=8)
        dish = s3d.at(s3d.material(s3d.cut(dish_outer, dish_cut), *CERAMIC), z=0)

        # Raised center chimney cradle (40 mm dia, 24 mm tall, seated on dish floor z=8)
        cradle = s3d.at(s3d.material(s3d.cylinder("center_cradle", 40, 24), *CERAMIC), z=8)

        # Charred Palo Santo wood stick (14 mm dia, 120 mm tall, seated on cradle top z=32)
        stick = s3d.at(s3d.material(s3d.cylinder("palo_santo_stick", 14, 120), *BARK), z=32)

        # Glowing ember tip at top of stick (z=152..160)
        ember = s3d.at(s3d.material(s3d.cylinder("ember_tip", 14, 8), *EMBER), z=152)

    return s3d.assembly("incense_palo_santo_dish", dish, cradle, stick, ember)
