"""Rust C12 hazmat skin small wood box seated at z=0: yellow and charcoal hazard-striped compact stash crate with hinged lid, padlock hasp, and slatted sides."""
import sand3d as s3d

WOOD = ("oak", "#8a6a42")
YELLOW = ("painted_metal", "#e5b822")
CHARCOAL = ("painted_metal", "#2a2d34")
STEEL = ("brushed_steel", "#9aa0a6")


def build():
    parts = []
    # slatted crate body (350 x 320 x 480)
    for sx in (-165, 165):
        for sy in (-150, 150):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 20, 20, 480), *WOOD), x=sx, y=sy, z=0))
    for z in (0, 150, 300, 450):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_f_{z}", 350, 16, 60), *WOOD), y=-152, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_b_{z}", 350, 16, 60), *WOOD), y=152, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_l_{z}", 16, 320, 60), *WOOD), x=-167, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_r_{z}", 16, 320, 60), *WOOD), x=167, z=z))
    # hinged lid (top at 550)
    parts.append(s3d.at(s3d.material(s3d.box("lid", 350, 320, 70), *WOOD), z=480))
    # hazard stripes on lid front
    for i, sx in enumerate((-120, -40, 40, 120)):
        parts.append(s3d.at(s3d.material(s3d.box(f"hazard_{i}", 40, 12, 70), *(YELLOW if i % 2 == 0 else CHARCOAL)), x=sx, y=-166, z=480))
    # padlock hasp
    parts.append(s3d.at(s3d.material(s3d.box("hasp", 60, 16, 90), *STEEL), y=-166, z=430))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("padlock", 40, 24), *CHARCOAL), y=-176, z=455, rx=90))
    return s3d.assembly("c12_hazard_small_wood_box", *parts)
