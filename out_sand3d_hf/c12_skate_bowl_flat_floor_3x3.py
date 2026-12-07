"""C12 3000x3000x200 mm troweled concrete bowl flat-bottom slab seated at z=0 with crisp flush edges and a centered 240 mm circular recessed steel pool main-drain grate (12-facet) sunk into the slab."""
import sand3d as s3d

W, D, H = 3000, 3000, 200
CONC = ("concrete", "#d6d2c6")
STEEL = ("steel", "#555c64")


def build():
    slab = s3d.material(s3d.box("bowl_floor_slab", W, D, H - 12), *CONC)
    slab = s3d.hole(slab, 240, on=(0, 0), depth=12)
    with s3d.facets(12):
        grate = s3d.material(s3d.cylinder("bowl_drain_grate", 232, 24), *STEEL)
        grate = s3d.at(grate, z=H - 24)
    return s3d.assembly("c12_skate_bowl_flat_floor_3x3", slab, grate)
