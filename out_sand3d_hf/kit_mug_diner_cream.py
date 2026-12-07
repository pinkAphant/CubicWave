"""Retro diner cream ceramic mug with pedestal foot and coffee 128x94x108 mm."""
import sand3d as s3d

CREAM = ("ceramic", "#EFE7D6")
GREEN = ("ceramic", "#2F6E4E")
COFFEE = ("water", "#3B2416")


def build():
    parts = []
    with s3d.facets(6):
        # flared pedestal foot (6-gon, pointy axes via rz=30)
        foot = s3d.material(s3d.cone("flared_pedestal_foot", 80, 16, d2=56), *CREAM)
        foot = s3d.at(foot, z=0, rz=30)
        parts.append(foot)
        # mug body: open tube + thick base disc (no boolean needed)
        body = s3d.material(s3d.tube("diner_mug_body", 94, 68, 92), *CREAM)
        body = s3d.at(body, z=16, rz=30)
        parts.append(body)
        base = s3d.material(s3d.cylinder("mug_base_disc", 72, 14), *CREAM)
        base = s3d.at(base, z=14)
        parts.append(base)
        # thick rolled rim embedded into the body top, pointy axes
        rim = s3d.material(s3d.tube("rolled_rim", 96, 62, 12), *CREAM)
        rim = s3d.at(rim, z=94, rz=30)
        parts.append(rim)
        # coffee surface recessed below the rim, crossing the cavity wall
        coffee = s3d.material(s3d.cylinder("coffee_surface", 70, 10), *COFFEE)
        coffee = s3d.at(coffee, z=76, rz=30)
        parts.append(coffee)
        # green racing stripe band
        stripe = s3d.material(s3d.cylinder("green_stripe_band", 86, 16), *GREEN)
        stripe = s3d.at(stripe, z=48, rz=30)
        parts.append(stripe)
    with s3d.facets(5):
        # chunky ear handle in the XZ plane, rooted inside the side wall
        handle = s3d.material(
            s3d.wire("chunky_ear_handle",
                     [(36, 0, 36), (82, 0, 50), (82, 0, 74), (36, 0, 92)], 10, fillet=6),
            *CREAM)
        parts.append(handle)
    return s3d.assembly("kit_mug_diner_cream", *parts)
