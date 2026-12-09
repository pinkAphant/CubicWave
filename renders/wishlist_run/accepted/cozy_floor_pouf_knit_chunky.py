"""Chunky cable-knit cotton floor pouf ottoman seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#E8DFD0")
RIB = ("fabric", "#D6C9B6")
BUTTON = ("fabric", "#C4B49E")


def build():
    parts = []
    with s3d.facets(12):
        # Plump oblate sphere pouf body (540 x 540 x 320)
        pouf = s3d.at(
            s3d.material(s3d.sphere("pouf_body", 540), *FABRIC),
            z=180,
        )
        parts.append(pouf)

        # Ribbed equatorial knit bands (stepped in X/Y to avoid coplanar z-fighting)
        for i, bz in enumerate((110, 180, 250)):
            band = s3d.at(
                s3d.material(s3d.cylinder(f"knit_band_{i}", 548, 16), *RIB),
                z=bz,
            )
            parts.append(band)

        # Braided top button
        button = s3d.at(
            s3d.material(s3d.cylinder("top_braided_button", 64, 24), *BUTTON),
            z=436,
        )
        parts.append(button)

    return s3d.assembly("cozy_floor_pouf_knit_chunky", *parts)
