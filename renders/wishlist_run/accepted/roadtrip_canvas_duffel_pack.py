"""Cylindrical military canvas duffel bag with end pockets, webbing straps, and brass D-rings."""
import sand3d as s3d

FABRIC = ("fabric", "#4C583E")
WEBBING = ("fabric", "#363E2C")
BRASS = ("brass", "#C89B3C")


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.at(s3d.cylinder("canvas_barrel", 320, 620), x=-310, z=170, ry=90)
        parts.append(s3d.material(body, *FABRIC))
        for sx in (-1, 1):
            pocket = s3d.at(s3d.cylinder(f"end_pocket_{sx}", 280, 30), x=sx * 310 - 15, z=170, ry=90)
            parts.append(s3d.material(pocket, *FABRIC))

    # Twin webbing carry straps over the top
    for sx in (-1, 1):
        strap = s3d.at(s3d.box(f"carry_strap_{sx}", 36, 22, 120), x=sx * 140, y=0, z=220)
        parts.append(s3d.material(strap, *WEBBING))
    # Brass D-rings on strap bases
    for sx in (-1, 1):
        with s3d.facets(8):
            ring = s3d.at(s3d.torus(f"d_ring_{sx}", 44, 10), x=sx * 140, y=-120, z=240, rx=90)
            parts.append(s3d.material(ring, *BRASS))

    return s3d.assembly("roadtrip_canvas_duffel_pack", *parts)
