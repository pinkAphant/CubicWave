"""Japanese winter kotatsu low table with quilted futon skirt (900x900x420 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
FABRIC = ("fabric", "#2A4D69")
FABRIC_ALT = ("fabric", "#3B6484")


def build():
    parts = []
    # Four walnut legs seated at z=0
    for sx in (-380, 380):
        for sy in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 360), *WALNUT), x=sx, y=sy, z=0))
    # Draped quilted futon skirt (hollow box open at bottom)
    skirt = s3d.at(s3d.material(s3d.box("futon_skirt", 820, 820, 320), *FABRIC), z=20)
    skirt_cav = s3d.at(s3d.box("skirt_cav", 780, 780, 300), z=0)
    skirt = s3d.cut(skirt, skirt_cav)
    parts.append(skirt)
    # Quilted diamond seam strips on skirt top
    for i, sx in enumerate((-240, 0, 240)):
        parts.append(s3d.at(s3d.material(s3d.box(f"quilt_x_{i}", 24, 820, 12), *FABRIC_ALT), x=sx, z=336))
        parts.append(s3d.at(s3d.material(s3d.box(f"quilt_y_{i}", 820, 24, 12), *FABRIC_ALT), y=sx, z=336))
    # Thick walnut tabletop at z=360..420
    top = s3d.at(s3d.material(s3d.box("kotatsu_top", 900, 900, 60), *WALNUT), z=360)
    parts.append(s3d.chamfer(top, 10))
    return s3d.assembly("wf_jp_kotatsu_heated_table", *parts)
