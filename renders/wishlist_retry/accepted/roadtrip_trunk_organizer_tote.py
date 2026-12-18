"""580x380x280 mm 3-compartment collapsible trunk organizer seated at z=0: fabric tote with mesh side pockets and aluminium carry handles."""
import sand3d as s3d

FABRIC = ("fabric", "#282C30")
MESH = ("fabric", "#3A4048")
ALU = ("aluminium", "#C4CCD2")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("tote_floor", 580, 380, 24), *FABRIC))
    parts.append(s3d.at(s3d.material(s3d.box("tote_wall_front", 580, 20, 256), *FABRIC), y=-180, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tote_wall_back", 580, 20, 256), *FABRIC), y=180, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tote_wall_left", 20, 340, 256), *FABRIC), x=-280, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("tote_wall_right", 20, 340, 256), *FABRIC), x=280, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("divider_0", 16, 340, 220), *FABRIC), x=-95, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("divider_1", 16, 340, 220), *FABRIC), x=95, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("mesh_pocket_0", 16, 280, 180), *MESH), x=-292, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("mesh_pocket_1", 16, 280, 180), *MESH), x=292, z=40))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_left", 16, 120), *ALU), x=-292, y=-60, z=250, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_right", 16, 120), *ALU), x=292, y=-60, z=250, rx=90))
    return s3d.assembly("roadtrip_trunk_organizer_tote", *parts)
