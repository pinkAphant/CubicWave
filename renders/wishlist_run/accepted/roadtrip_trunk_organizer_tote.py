"""Collapsible 3-compartment fabric trunk organizer tote with mesh side pockets."""
import sand3d as s3d

FABRIC = ("fabric", "#282C30")
ALU = ("aluminium", "#C4CCD2")
MESH = ("fabric", "#3A4048")


def build():
    parts = []
    # Main fabric tote body (580 x 380 x 260)
    parts.append(s3d.at(s3d.material(s3d.box("tote_body", 580, 380, 260), *FABRIC), z=0))
    # 3-compartment top dividers (z = 260..280)
    for dx in (-96, 96):
        parts.append(s3d.at(s3d.material(s3d.box(f"divider_{dx}", 12, 360, 20), *FABRIC), x=dx, z=260))

    # Mesh side pockets on front (-Y) and back (+Y)
    for sy in (-194, 194):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_pocket_{sy}", 480, 12, 140), *MESH), y=sy, z=60))

    # Aluminium carry handles on left (-X) and right (+X)
    with s3d.facets(8):
        for sx in (-282, 282):
            parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sx}", 16, 140, 16), *ALU), x=sx, z=220))

    return s3d.assembly("roadtrip_trunk_organizer_tote", *parts)
