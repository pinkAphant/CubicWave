"""Rough-hewn Himalayan salt crystal on a walnut ring, 148 x 148 x 224 mm."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3C24")
SALT = ("light", "#FF8C5A")


def build():
    with s3d.facets(8):
        base_profile = s3d.poly([(0, 0), (64, 0), (70, 8), (70, 22), (60, 34), (0, 34)])
        base = s3d.material(s3d.revolve("turned_walnut_ring_base", base_profile), *WALNUT)
        rock = s3d.loft("rough_hewn_glowing_salt_crystal",
            s3d.at(s3d.polygon(8, 112), z=28),
            s3d.at(s3d.polygon(8, 148), z=72, rz=0),
            s3d.at(s3d.polygon(8, 126), z=158, rz=4),
            s3d.at(s3d.polygon(6, 68), z=214, rz=17),
            s3d.at(s3d.polygon(5, 16), z=224, rz=8))
        rock = s3d.material(rock, *SALT)
    return s3d.assembly("salt_lamp_himalayan", base, rock)
