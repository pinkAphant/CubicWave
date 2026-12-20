"""Dwarven Tower Pavise 680x180x1180 mm seated at z=0: heavy faceted steel tower shield with brass chevron ribs, viewing slit, and ground spike."""
import sand3d as s3d

STEEL = ("steel", "#4A5058")
BRASS = ("brass", "#D8A84E")
OAK = ("oak", "#6E4A2B")


def build():
    parts = []
    # bottom ground spike seated at z=0
    with s3d.facets(8):
        spike = s3d.at(s3d.cone("ground_spike", 48, 120, d2=10), z=0)
        parts.append(s3d.material(spike, *STEEL))
    # heavy faceted rectangular tower shield body
    body = s3d.at(s3d.chamfer(s3d.box("pavise_body", 680, 36, 1060), 10), z=120)
    slit = s3d.at(s3d.box("viewing_slit", 260, 60, 34), y=0, z=820)
    body = s3d.cut(body, slit)
    parts.append(s3d.material(body, *STEEL))
    # brass chevron ribs
    for i, z in enumerate((300, 520, 740)):
        rib = s3d.at(s3d.box(f"chevron_rib_{i}", 560, 16, 40), y=-24, z=z)
        parts.append(s3d.material(rib, *BRASS))
    # oak rear grip bar
    grip = s3d.at(s3d.box("rear_grip", 60, 60, 300), y=48, z=500)
    parts.append(s3d.material(grip, *OAK))
    return s3d.assembly("rpg_shield_dwarven_pavise", *parts)
