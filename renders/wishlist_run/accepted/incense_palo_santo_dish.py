"""Minimalist ceramic Palo Santo holder dish with raised center chimney cradle and charred wood stick."""
import sand3d as s3d

CERAMIC = ("ceramic", "#D8CFC0")
BARK = ("bark", "#6E4A2E")
EMBER = ("light", "#FF6B26")


def build():
    with s3d.facets(12):
        # Shallow ceramic dish (124 x 124 x 16 at z=0)
        dish = s3d.at(
            s3d.material(s3d.cylinder("holder_dish", 124, 16), *CERAMIC),
            z=0,
        )
        # Raised center chimney cradle (d=36, h=24 at z=16)
        chimney = s3d.at(
            s3d.material(s3d.cylinder("chimney_cradle", 36, 24), *CERAMIC),
            z=16,
        )
        # Charred Palo Santo wood stick (d=12, h=48 at z=16)
        stick = s3d.at(
            s3d.material(s3d.cylinder("palo_santo_stick", 12, 48), *BARK),
            z=16,
        )
        # Glowing ember tip at top of stick (z=64..72)
        ember = s3d.at(
            s3d.material(s3d.sphere("ember_tip", 12), *EMBER),
            z=64,
        )

    return s3d.assembly("incense_palo_santo_dish", dish, chimney, stick, ember)
