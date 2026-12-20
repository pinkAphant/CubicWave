"""Green highway milepost marker with U-channel post and octagonal sign plate."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
GREEN = ("painted_metal", "#1E6B42")


def build():
    base = s3d.at(s3d.material(s3d.box("u_channel_base", 180, 120, 20), *STEEL), z=0)
    post = s3d.at(s3d.material(s3d.box("u_channel_post", 60, 60, 1000), *STEEL), z=20)
    with s3d.facets(8):
        plate = s3d.at(s3d.material(s3d.box("milepost_plate", 120, 20, 160), *GREEN), z=1020)
    return s3d.assembly("roadside_highway_milepost_marker", base, post, plate)
