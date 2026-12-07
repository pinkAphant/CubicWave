"""Twin steel fuel drums strapped on a wooden cargo pallet skid 1420x920x1080 mm."""
import sand3d as s3d

WOOD = ("pine", "#A67E50")
DRUM_A = ("painted_metal", "#B0362A")
DRUM_B = ("painted_metal", "#345E84")
STRAP = ("steel", "#3A3F45")


def build():
    parts = []
    for py in (-360, 0, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{py}", 1420, 120, 120), *WOOD), y=py, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pallet_deck", 1420, 920, 36), *WOOD), z=120))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_l", 580, 910), *DRUM_A), x=-340, z=156))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_r", 580, 910), *DRUM_B), x=340, z=156))
    parts.append(s3d.at(s3d.material(s3d.box("tie_strap", 1320, 610, 36), *STRAP), z=580))
    return s3d.assembly("barrel_twin_pallet", *parts)
