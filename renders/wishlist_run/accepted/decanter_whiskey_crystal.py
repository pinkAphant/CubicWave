"""Square cut-crystal whiskey decanter with faceted stopper and amber spirit."""
import sand3d as s3d

GLASS = ("glass", "#e2f4f8")
STOPPER = ("glass", "#d4eef4")
SPIRIT = ("water", "#c87228")


def build():
    parts = []
    with s3d.facets(8):
        # Square cut-crystal body (118 x 118 x 180)
        body = s3d.at(s3d.material(s3d.box("decanter_body", 118, 118, 180), *GLASS), z=0)
        parts.append(body)

        # Amber whiskey spirit inside (102 x 102 x 120)
        spirit = s3d.at(s3d.material(s3d.box("amber_spirit", 102, 102, 120), *SPIRIT), z=0)
        parts.append(spirit)

        # Neck collar (z=180..204)
        collar = s3d.at(s3d.material(s3d.box("decanter_collar", 64, 64, 24), *GLASS), z=180)
        parts.append(collar)

        # Faceted glass stopper (z=204..248)
        stopper = s3d.at(s3d.material(s3d.box("crystal_stopper", 56, 56, 44), *STOPPER), z=204)
        parts.append(stopper)

    return s3d.assembly("decanter_whiskey_crystal", *parts)
