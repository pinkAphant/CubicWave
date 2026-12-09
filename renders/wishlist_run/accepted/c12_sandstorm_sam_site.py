"""Rust C12 sandstorm skin sam site seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("painted_metal", "#c8b08a")
OLIVE = ("painted_metal", "#555d42")
STEEL = ("steel", "#383d42")
GLASS = ("glass", "#9fdcef")
def box(name, w, d, h, x=0, y=0, z=0, mat=TAN):
    signature = repr((name, w, d, h, x, y, z)).encode()
    suffix = __import__("hashlib").blake2s(signature, digest_size=4).hexdigest()
    return s3d.material(s3d.at(s3d.box(f"{name}_{suffix}", w, d, h), x=x, y=y, z=z), *mat)
def launcher():
    parts = [box("launcher_base", 1200, 1200, 120, mat=STEEL), box("launcher_pedestal", 520, 520, 520, z=120, mat=OLIVE)]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("launcher_pod", 520, 900), *TAN), x=-450, z=900, ry=90))
    for i, (y, z) in enumerate(((-180, 760), (180, 760), (-180, 1120), (180, 1120))):
        parts.append(box(f"launcher_tube_{i}", 900, 260, 260, x=100, y=y, z=z, mat=OLIVE))
    parts.append(box("launcher_radar_mast", 100, 100, 650, x=-420, y=350, z=640, mat=STEEL))
    parts.append(box("launcher_radar", 520, 80, 360, x=-420, y=350, z=1290, mat=GLASS))
    return s3d.assembly("c12_sandstorm_sam_site", *parts)
PIECE_META = {"colliderMode": "trimesh"}
def build():
    return launcher()
