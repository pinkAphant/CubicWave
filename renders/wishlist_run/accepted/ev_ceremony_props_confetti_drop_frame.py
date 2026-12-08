"""Overhead truss beam with suspended confetti drop-bag net."""
import sand3d as s3d

ALUM = ("aluminium", "#C4CCD4")
BAG = ("fabric", "#20242A")
CONFETTI = ("painted_metal", "#E8B84B")


def build():
    parts = []
    for sx in (-1160, 1160):
        parts.append(s3d.at(s3d.material(s3d.box(f"truss_post_{sx}", 80, 80, 2550), *ALUM), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("truss_beam", 2400, 120, 100), *ALUM), z=2550))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drop_bag", 420, 420), *BAG), z=1750))
        parts.append(s3d.at(s3d.material(s3d.cylinder("confetti_puff", 320, 120), *CONFETTI), z=1630))
    return s3d.assembly("ev_ceremony_props_confetti_drop_frame", *parts)
