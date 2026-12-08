"""sd_easter_basket_woven_handle_painted_eggs — 380x320x380 mm woven wicker Easter basket.

Flared oak basketry bowl (s3d.facets(12)) with arched twisted handle, leaf-green
pastel grass shred, and 7 painted ceramic eggs.
"""
import sand3d as s3d

OAK = ("oak", "#C2965A")
LEAF = ("leaf", "#8CE064")
EGG_A = ("ceramic", "#F4A8C8")
EGG_B = ("ceramic", "#98D8F4")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "basket_body",
    "mass_kg": {"basket_body": 1.2},
    "root_extras": {"propRole": "easter_basket", "socketType": "prop", "contactDots": []},
}


def build():
    with s3d.facets(12):
        # flared basketry bowl: outer cone minus inner cone cavity
        outer = s3d.cone("basket_body", 240, 150, d2=380)
        inner = s3d.at(s3d.cone("basket_cavity", 200, 130, d2=340), z=20)
        body = s3d.material(s3d.cut(outer, inner), *OAK)
        body = s3d.at(body, z=0)

        # arched twisted handle: half-torus over the top, ends embedded in the rim
        handle = s3d.material(s3d.wire("basket_handle", [(-170, 0, 140), (-170, 0, 250),
                                                          (0, 0, 380), (170, 0, 250),
                                                          (170, 0, 140)], 20), *OAK)

        # pastel grass shred mound
        grass = s3d.material(s3d.dome("grass_shred", 300, 40), *LEAF)
        grass = s3d.at(grass, z=130)

    # 7 painted ceramic eggs nestled in the grass
    eggs = []
    with s3d.facets(6):
        for i, (ex, ey, mat) in enumerate([
                (0, 0, EGG_A), (-70, -40, EGG_B), (70, -40, EGG_A),
                (-60, 50, EGG_B), (60, 50, EGG_A), (-20, -70, EGG_B), (30, 70, EGG_B)]):
            egg = s3d.material(s3d.sphere(f"painted_egg_{i}", 56), *mat)
            egg = s3d.at(egg, x=ex, y=ey, z=150)
            eggs.append(egg)

    return s3d.assembly("sd_easter_basket_woven_handle_painted_eggs", body, handle, grass, *eggs)
