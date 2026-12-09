"""Rust C12 forest skin small wood box seated at z=0: olive drab and dark oak compact stash crate with hinged lid, padlock hasp, and slatted sides."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#7A8088")


def build():
    parts = []
    # Four corner posts (30 x 30 x 300)
    for i, (px, py) in enumerate(((-150, -150), (150, -150), (-150, 150), (150, 150))):
        parts.append(s3d.at(s3d.material(s3d.box("crate_post_%d" % i, 30, 30, 300), *OAK), x=px, y=py, z=0))
    # Bottom slats (300 x 300 x 20)
    for i, sy in enumerate((-100, 0, 100)):
        parts.append(s3d.at(s3d.material(s3d.box("crate_bottom_%d" % i, 300, 90, 20), *OAK), y=sy, z=0))
    # Side slats (300 x 20 x 280)
    for i, sy in enumerate((-150, 150)):
        parts.append(s3d.at(s3d.material(s3d.box("crate_side_%d" % i, 300, 20, 280), *OAK), y=sy, z=20))
    # End slats (20 x 300 x 280)
    for i, sx in enumerate((-150, 150)):
        parts.append(s3d.at(s3d.material(s3d.box("crate_end_%d" % i, 20, 300, 280), *OAK), x=sx, z=20))
    # Hinged lid (350 x 380 x 50)
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 350, 380, 50), *OLIVE), z=300))
    # Padlock hasp (30 x 20 x 60)
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 30, 20, 60), *STEEL), y=-160, z=260))
    return s3d.assembly("c12_forest_small_wood_box", *parts)
