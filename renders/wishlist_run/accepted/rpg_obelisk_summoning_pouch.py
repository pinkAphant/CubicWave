"""Summoning Obelisk 900x900x2400 mm seated at z=0: octagonal rock stepped base,
tapered square rock shaft with four vertical cyan rune channels, pyramidion cap."""
import sand3d as s3d

ROCK = ("rock", "#686E74")
ROCK2 = ("rock", "#7E848A")
RUNE = ("light", "#48D8FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("base_step_1", 900, 220), z=0), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("base_step_2", 640, 180), z=220), *ROCK2))
    shaft = s3d.loft("obelisk_shaft",
                     s3d.at(s3d.rect(460, 460), z=400),
                     s3d.at(s3d.rect(300, 300), z=2000))
    parts.append(s3d.material(shaft, *ROCK2))
    for i, (rx, ry) in enumerate(((0, -215), (0, 215), (-215, 0), (215, 0))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rune_channel_{i}", 40, 40, 1300), x=rx, y=ry, z=550), *RUNE))
    with s3d.facets(4):
        parts.append(s3d.material(
            s3d.at(s3d.cone("pyramidion_cap", 420, 400, d2=0), z=2000), *ROCK))
    return s3d.assembly("rpg_obelisk_summoning_pouch", *parts)
