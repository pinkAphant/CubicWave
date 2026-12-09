"""Wall Iron Torch Sconce 220x280x620 mm seated at z=0: steel diamond backplate, ringed bracket, angled oak pitch torch with flame."""
import sand3d as s3d

STEEL = ("steel", "#2C3038")
OAK = ("oak", "#5E4028")
FLAME = ("light", "#FF7828")


def build():
    parts = []
    # Diamond backplate seated at z=0 (8-gon rotated 45 deg)
    with s3d.facets(8):
        plate = s3d.at(s3d.cylinder("sconce_backplate", 220, 24), z=110, rx=90)
        plate = s3d.at(plate, z=110, ry=45)
        parts.append(s3d.material(plate, *STEEL))
    # Bracket arm reaching out from the plate
    parts.append(s3d.material(
        s3d.at(s3d.box("sconce_bracket", 40, 120, 40), y=-70, z=220), *STEEL))
    # Ringed bracket holding the torch
    with s3d.facets(8):
        ring = s3d.at(s3d.torus("sconce_ring", 110, 20), y=-130, z=250)
        parts.append(s3d.material(ring, *STEEL))
    # Angled oak pitch torch
    with s3d.facets(8):
        torch = s3d.at(s3d.cylinder("pitch_torch", 44, 340), y=-130, z=240)
        torch = s3d.at(torch, rx=-14)
        parts.append(s3d.material(torch, *OAK))
        # Flame tip
        flame = s3d.at(s3d.cone("torch_flame", 70, 130), y=-212, z=500)
        parts.append(s3d.material(flame, *FLAME))
    return s3d.assembly("dungeon_light_wall_torch_sconce", *parts)
