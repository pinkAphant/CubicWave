"""Open-top scrap iron crucible furnace on four braced steel legs 820x820x1180 mm."""
import sand3d as s3d

IRON = ("steel", "#383C40")
CRUCIBLE = ("rock", "#4C4B49")
MOLTEN = ("light", "#FF8A22")
RUST = ("painted_metal", "#80432A")


def build():
    parts = []
    for lx, ly in ((-300, -300), (300, -300), (-300, 300), (300, 300)):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 64, 64, 460), *IRON), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_ring", 680, 680, 54), *IRON), z=420))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("crucible_pot", 660, 520, 660), *CRUCIBLE), z=470))
        parts.append(s3d.at(s3d.material(s3d.cylinder("molten_pool", 510, 60), *MOLTEN), z=1040))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_under", 420, 140), *RUST), z=260))
    return s3d.assembly("furnace_scrap_crucible", *parts)
