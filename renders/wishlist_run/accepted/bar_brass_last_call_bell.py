"""Wall-bracket oak plaque suspending a flared brass ship's bell with braided lanyard."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
BRASS = ("brass", "#C9A24B")
FABRIC = ("fabric", "#E4DCC4")


def build():
    plaque = s3d.at(s3d.material(s3d.box("oak_wall_plaque", 110, 24, 178), *OAK), y=42, z=0)
    arm = s3d.at(s3d.material(s3d.box("oak_bracket_arm", 36, 68, 24), *OAK), y=0, z=154)
    with s3d.facets(12):
        bell = s3d.at(s3d.material(s3d.cone("brass_ship_bell", 118, 108, d2=44), *BRASS), y=0, z=24)
        lanyard = s3d.at(s3d.material(s3d.cylinder("braided_pull_lanyard", 14, 110), *FABRIC), y=0, z=0)
    return s3d.assembly("bar_brass_last_call_bell", plaque, arm, bell, lanyard)
