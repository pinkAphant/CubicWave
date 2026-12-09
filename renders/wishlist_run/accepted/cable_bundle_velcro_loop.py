"""Neatly coiled figure-8 laptop power cord cinched by an orange velcro strap."""
import sand3d as s3d

RUBBER = ("rubber", "#282A2E")
VELCRO = ("fabric", "#D95B26")


def build():
    parts = []
    # Figure-8 coiled rubber cord seated at z=0
    with s3d.facets(8):
        for i, (cx, cy) in enumerate(((-32, 0), (32, 0))):
            parts.append(s3d.at(s3d.material(s3d.torus(f"cord_loop_{i}", 68, 16), *RUBBER), x=cx, y=cy, z=8))
        # Waist cinch strap
        parts.append(s3d.at(s3d.material(s3d.box("velcro_strap", 22, 58, 34), *VELCRO), x=0, y=0, z=0))
    return s3d.assembly("cable_bundle_velcro_loop", *parts)
