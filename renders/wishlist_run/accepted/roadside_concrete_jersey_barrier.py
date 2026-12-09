"""2400x620x820 mm precast concrete Jersey highway barrier seated at z=0: flared-foot `concrete` (#888a84) New Jersey profile wall segment with forklift slots and top lifting loops (`s3d.facets(8)`)."""
import sand3d as s3d

CONC = ("concrete", "#888A84")
STEEL = ("steel", "#585E64")


def build():
    parts = []
    # New Jersey cross-section (base 620 wide, 820 tall) extruded along X
    prof = s3d.poly([(-310, 0), (310, 0), (310, 120), (110, 320), (110, 820), (-110, 820), (-110, 320), (-310, 120)])
    wall = s3d.extrude("jersey_wall", prof, 2400)
    wall = s3d.at(wall, rx=90, rz=90, x=-1200)
    parts.append(s3d.material(wall, *CONC))
    # Forklift slots through the flared foot
    for sx in (-600, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"slot_{sx}", 200, 700, 120), *STEEL), x=sx, z=0))
    # Top lifting loops
    with s3d.facets(8):
        for sx in (-800, 0, 800):
            parts.append(s3d.at(s3d.material(s3d.torus(f"loop_{sx}", 120, 24), *STEEL), x=sx, z=820, ry=90))
    return s3d.assembly("roadside_concrete_jersey_barrier", *parts)
