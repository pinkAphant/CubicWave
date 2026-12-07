"""kit_frying_pan_copper: 260 x 440 x 60 mm Copper saute pan with upswept brass handle."""
import sand3d as s3d

COPPER = ("copper", "#C77346")
STEEL = ("brushed_steel", "#D0D5DA")
BRASS = ("brass", "#D6A84A")


def build():
    with s3d.facets(12):
        wall = s3d.at(s3d.material(s3d.tube("pan_wall", 260, 240, 54), *COPPER), z=10)
        bottom = s3d.at(s3d.material(s3d.cylinder("pan_bottom", 260, 12), *COPPER), z=0)
        basin = s3d.at(s3d.material(s3d.cylinder("pan_basin", 236, 10), *STEEL), z=12)
        rivet = s3d.at(s3d.material(s3d.cylinder("handle_rivet", 24, 18), *BRASS), y=138, z=16)
        handle = s3d.at(s3d.material(s3d.box("pan_handle", 26, 180, 16), *BRASS),
                        y=220, z=26, rx=-6)
    return s3d.assembly("kit_frying_pan_copper", wall, bottom, basin, rivet, handle)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_frying_pan_copper.glb")
