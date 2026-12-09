"""72x72x240 mm aerosol brake-cleaner spray can seated at z=0."""
import sand3d as s3d

TIN = ("painted_metal", "#C82824")
CAP = ("plastic", "#242628")
STRAW = ("plastic", "#E8E4D8")


def build():
    with s3d.facets(12):
        can = s3d.at(s3d.material(s3d.cylinder("brake_can_body", 72, 204), *TIN), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("spray_nozzle_cap", 56, 36), *CAP), z=204)
        straw = s3d.at(s3d.material(s3d.cylinder("spray_straw", 10, 120), *STRAW), x=31, z=60)
    return s3d.assembly("longdrive_steel_brake_cleaner_can", can, cap, straw)
