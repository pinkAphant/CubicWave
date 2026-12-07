"""Classic rusted 20L stamped-steel jerrycan with triple-bar handle and cam-lock spout (345x165x470 mm)."""
import sand3d as s3d

RUST_RED = ("painted_metal", "#8C3326")
RUST_DARK = ("steel", "#5C3524")
STEEL = ("steel", "#4A4E52")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("can_body", 345, 165, 390), *RUST_RED), 14)
    parts.append(body)
    # Stamped X-reinforcement ribs on both side faces
    for sy, sign in ((-83, -1), (83, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_a_{sign}", 210, 8, 22), *RUST_DARK), y=sy, z=195, ry=42))
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_b_{sign}", 210, 8, 22), *RUST_DARK), y=sy, z=195, ry=-42))
    # Recessed top shoulder & triple-bar carry handle
    parts.append(s3d.at(s3d.material(s3d.box("top_collar", 230, 120, 18), *RUST_RED), x=-25, z=385))
    for hx in (-120, 55):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_post_{hx}", 18, 120, 68), *RUST_DARK), x=hx, z=390))
    for hy in (-44, 0, 44):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_bar_{hy}", 195, 18, 18), *RUST_RED), x=-32, y=hy, z=452))
    # Angled cam-lock pouring spout and latch clip
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_neck", 46, 70), *STEEL), x=122, z=382, ry=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_cap", 54, 20), *RUST_DARK), x=145, z=435, ry=28))
    parts.append(s3d.at(s3d.material(s3d.box("cam_latch", 20, 16, 48), *STEEL), x=106, z=400, ry=15))
    asm = s3d.assembly("jerrycan_wehrmacht_20l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
