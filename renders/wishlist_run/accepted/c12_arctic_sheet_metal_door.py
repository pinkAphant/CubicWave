"""Rust C12 arctic skin sheet metal door seated at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
STEEL = ("steel", "#373E46")
BRASS = ("brass", "#C9A24B")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("threshold", 100, 900, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 100, 60, 2000), *STEEL), y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 100, 60, 2000), *STEEL), y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 100, 900, 60), *STEEL), z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 40, 780, 1900), *WHITE), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("brace_a", 20, 780, 60), *BLUE), x=-30, z=600, ry=28))
    parts.append(s3d.at(s3d.material(s3d.box("brace_b", 20, 60, 1200), *BLUE), x=-30, z=350))
    parts.append(s3d.at(s3d.material(s3d.box("lever_handle", 30, 140, 24), *BRASS), x=-45, y=-280, z=1000))
    return s3d.assembly("c12_arctic_sheet_metal_door", *parts)
