"""Polished walnut desktop cigar humidor box with brass quadrant hinges and hygrometer dial."""
import sand3d as s3d

WALNUT = ("walnut", "#68442A")
BRASS = ("brass", "#C9A24B")
DIAL_FACE = ("ceramic", "#F2EFE6")


def build():
    # Lower humidor body (260 x 210 x 96 at z=0..96)
    body = s3d.at(s3d.material(s3d.box("humidor_body", 260, 210, 96), *WALNUT), z=0)

    # Angled top lid (z=96..115)
    lid = s3d.at(s3d.material(s3d.box("humidor_lid", 260, 210, 19), *WALNUT), z=96)

    # Brass quadrant hinges on rear edge (+Y)
    hinges = []
    for hx in (-85, 85):
        hinges.append(s3d.at(s3d.material(s3d.box(f"brass_hinge_{hx}", 22, 14, 18), *BRASS), x=hx, y=102, z=88))

    # Front keyhole escutcheon & analog hygrometer dial on front (-Y)
    keylock = s3d.at(s3d.material(s3d.box("front_keylock", 20, 10, 28), *BRASS), y=-104, z=58)
    with s3d.facets(8):
        dial = s3d.at(s3d.material(s3d.cylinder("hygrometer_dial", 34, 10), *BRASS), x=72, y=-100, z=48, rx=90)
        face = s3d.at(s3d.material(s3d.cylinder("hygrometer_face", 26, 12), *DIAL_FACE), x=72, y=-102, z=48, rx=90)

    return s3d.assembly(
        "cigar_humidor_cedar",
        body, lid, *hinges, keylock, dial, face,
    )
