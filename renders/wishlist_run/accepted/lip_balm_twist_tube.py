"""Classic cylindrical lip balm stick with knurled twist dial and removable cap."""
import sand3d as s3d

BLUE = ("plastic", "#2E5A9E")
WHITE = ("plastic", "#E8ECEF")


def build():
    with s3d.facets(16):
        dial = s3d.at(
            s3d.material(s3d.cylinder("knurled_twist_dial", 20, 14), *WHITE),
            z=0,
        )
        body = s3d.at(
            s3d.material(s3d.cylinder("balm_tube_body", 20, 36), *BLUE),
            z=14,
        )
        cap = s3d.at(
            s3d.material(s3d.cylinder("removable_cap", 20, 18), *WHITE),
            z=50,
        )
    return s3d.assembly("lip_balm_twist_tube", dial, body, cap)
