"""Rust C12 arctic skin sheet metal door seated at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
STEEL = ("brushed_steel", "#A7B0B8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_plate", 900, 100, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 860, 60, 1960), *WHITE), y=10, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corrug_1", 820, 20, 220), *BLUE), y=-28, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("corrug_2", 820, 20, 220), *BLUE), y=-28, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("corrug_3", 820, 20, 220), *BLUE), y=-28, z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace", 820, 20, 60), *BLUE), y=-38, z=980, ry=30))
    parts.append(s3d.at(s3d.material(s3d.box("lever_handle", 140, 40, 30), *STEEL), x=320, y=-50, z=1000))
    return s3d.assembly("c12_arctic_sheet_metal_door", *parts)
