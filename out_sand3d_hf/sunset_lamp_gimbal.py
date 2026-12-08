"""Sunset projection desk lamp with open U-gimbal, 118 x 118 x 265 mm."""
import sand3d as s3d

METAL = ("painted_metal", "#26282E")
ORANGE = ("light", "#FF6B24")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("weighted_disc_foot", 118, 18), z=0), *METAL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("straight_stem", 16, 162), z=18), *METAL))
        parts.append(s3d.material(s3d.wire("u_gimbal_yoke", [
            (0, 0, 176), (-43, 0, 176), (-48, 0, 190), (-48, 0, 222),
            (48, 0, 222), (48, 0, 190), (43, 0, 176), (0, 0, 176)], 14), *METAL))
        head_profile = s3d.poly([(0, 0), (39, 0), (46, 15), (44, 35), (33, 49), (0, 54)])
        parts.append(s3d.material(s3d.at(s3d.revolve("convex_lens_head", head_profile), z=211), *ORANGE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("left_gimbal_pivot", 20, 12), x=-48, z=216), *METAL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("right_gimbal_pivot", 20, 12), x=48, z=216), *METAL))
    return s3d.assembly("sunset_lamp_gimbal", *parts)
