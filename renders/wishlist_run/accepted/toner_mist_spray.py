"""Cylindrical rosewater facial mist spray bottle with aluminium atomizer cap."""
import sand3d as s3d

GLASS = ("glass", "#F5DCE2")
ALU = ("aluminium", "#D4DAE0")


def build():
    with s3d.facets(20):
        body = s3d.at(s3d.material(s3d.cylinder("rosewater_bottle", 48, 112), *GLASS), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("atomizer_cap", 48, 28), *ALU), z=112)
        nozzle = s3d.at(s3d.material(s3d.cylinder("spray_nozzle", 16, 14), *ALU), z=140)
    return s3d.assembly("toner_mist_spray", body, cap, nozzle)
