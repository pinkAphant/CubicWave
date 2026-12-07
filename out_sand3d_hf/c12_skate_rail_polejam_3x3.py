"""c12_skate_rail_polejam_3x3: DIY street-spot pole-jam with curb kicker on concrete slab."""
import sand3d as s3d

CONCRETE = ("concrete", "#c8c5bc")
ROCK = ("rock", "#8d8981")
YELLOW = ("painted_metal", "#e5ba24")


def build():
    slab = s3d.material(
        s3d.at(s3d.box("street_slab", 3000, 3000, 200), z=0), *CONCRETE)
    kicker = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("curb_kicker", 500, 900, 140), x=-100, z=200), 20, "top"),
        *ROCK)
    with s3d.facets(10):
        collar = s3d.material(
            s3d.at(s3d.cylinder("footing_collar", 680, 140), x=760, z=200), *CONCRETE)
        pole = s3d.material(
            s3d.at(s3d.cylinder("pole_jam_bollard", 110, 1046), x=760, z=291, ry=35), *YELLOW)
    return s3d.assembly("c12_skate_rail_polejam_3x3", slab, kicker, collar, pole)
