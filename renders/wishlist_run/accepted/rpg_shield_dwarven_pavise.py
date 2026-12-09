"""Dwarven Tower Pavise 680x180x1180 mm seated at z=0: heavy faceted steel tower shield with brass chevron ribs, viewing slit, and ground spike."""
import sand3d as s3d

STEEL = ("steel", "#4A5058")
BRASS = ("brass", "#D8A84E")
IRON = ("steel", "#2E3238")


def build():
    parts = []
    # bottom ground spike seated at z=0
    with s3d.facets(8):
        spike = s3d.at(s3d.cone("ground_spike", 44, 120, d2=10), z=0)
        parts.append(s3d.material(spike, *IRON))
    # heavy faceted steel tower shield body
    body = s3d.at(s3d.chamfer(s3d.box("pavise_body", 680, 44, 1060), 14), y=-22, z=120)
    slit = s3d.at(s3d.box("viewing_slit", 220, 80, 34), y=-22, z=820)
    body = s3d.cut(body, slit)
    parts.append(s3d.material(body, *STEEL))
    # brass chevron ribs
    for i, zc in enumerate((300, 520, 740)):
        rib = s3d.at(s3d.box(f"chevron_rib_{i}", 560, 26, 40), y=-52, z=zc)
        parts.append(s3d.material(rib, *BRASS))
    # brass border frame
    for sx, tag in ((-1, "l"), (1, "r")):
        edge = s3d.at(s3d.box(f"border_edge_{tag}", 30, 60, 1060), x=sx * 325, y=-30, z=120)
        parts.append(s3d.material(edge, *BRASS))
    top = s3d.at(s3d.box("border_top", 680, 60, 30), y=-30, z=1150)
    parts.append(s3d.material(top, *BRASS))
    # rear grip bar
    grip = s3d.at(s3d.box("rear_grip", 40, 90, 300), y=31, z=500)
    parts.append(s3d.material(grip, *IRON))
    return s3d.assembly("rpg_shield_dwarven_pavise", *parts)
