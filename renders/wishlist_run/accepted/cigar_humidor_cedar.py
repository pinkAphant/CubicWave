"""Polished walnut desktop cigar humidor box with brass quadrant hinges, keyhole, and hygrometer dial."""
import sand3d as s3d

WALNUT = ("walnut", "#68442A")
BRASS = ("brass", "#C9A24B")
DIAL_FACE = ("ceramic", "#F4F0E6")


def build():
    parts = []
    # Main hollowed walnut humidor body (260 x 210 x 96 at z=0)
    body = s3d.at(s3d.material(s3d.box("humidor_body", 260, 210, 96), *WALNUT), z=0)
    parts.append(body)

    # Brass quadrant hinges on rear edge (+Y)
    with s3d.facets(8):
        for hx in (-85, 85):
            parts.append(
                s3d.at(s3d.material(s3d.cylinder(f"quadrant_hinge_{hx}", 24, 14), *BRASS), x=hx, y=98, z=78, rx=90)
            )

    # Front brass keyhole escutcheon (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("keyhole_plate", 24, 10, 34), *BRASS), y=-105, z=42))

    # Analog hygrometer dial on lid top
    with s3d.facets(8):
        parts.append(
            s3d.at(s3d.material(s3d.cylinder("hygrometer_bezel", 48, 10), *BRASS), x=72, y=36, z=96)
        )
        parts.append(
            s3d.at(s3d.material(s3d.cylinder("hygrometer_face", 38, 10), *DIAL_FACE), x=72, y=36, z=98)
        )

    return s3d.assembly("cigar_humidor_cedar", *parts)
