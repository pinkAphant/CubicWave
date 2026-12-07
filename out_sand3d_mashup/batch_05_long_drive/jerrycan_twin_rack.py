"""Twin-pack expedition jerrycan rack holding red gas and olive water cans (410x375x485 mm)."""
import sand3d as s3d

RED_CAN = ("painted_metal", "#9E2E26")
OLV_CAN = ("painted_metal", "#4A5939")
STEEL = ("steel", "#34373B")


def build():
    parts = []
    # Welded dual tray
    parts.append(s3d.at(s3d.material(s3d.box("dual_tray", 400, 375, 16), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("center_div", 390, 14, 240), *STEEL), z=16))
    for sy in (-182, 182):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_lip_{sy}", 400, 12, 55), *STEEL), y=sy, z=16))
    for idx, (cy, mat) in enumerate(((-94, RED_CAN), (94, OLV_CAN)), 1):
        c = s3d.chamfer(s3d.material(s3d.box(f"can_{idx}", 342, 162, 385), *mat), 12)
        parts.append(s3d.at(c, y=cy, z=16))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_top_{idx}", 170, 56, 16), *mat), x=-35, y=cy, z=458))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_l_{idx}", 16, 56, 62), *mat), x=-112, y=cy, z=398))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_r_{idx}", 16, 56, 62), *mat), x=42, y=cy, z=398))
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spout_{idx}", 44, 54), *STEEL), x=116, y=cy, z=396, ry=22))
    # Retaining tie-down bar across both cans
    parts.append(s3d.at(s3d.material(s3d.box("tie_bar", 26, 375, 14), *STEEL), x=-35, z=472))
    asm = s3d.assembly("jerrycan_twin_rack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
