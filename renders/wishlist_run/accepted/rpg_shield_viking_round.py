"""Viking Round Boss Shield 720x120x720 mm seated at z=0: planked pine circular board
with steel rim band, hemispherical steel center umbo boss, and rear grip bar (s3d.facets(12))."""
import sand3d as s3d

PINE = ("pine", "#a87c4c")
STEEL = ("steel", "#525a64")
UMBO = ("steel", "#8c949c")


def build():
    with s3d.facets(12):
        board = s3d.at(s3d.material(s3d.cylinder("shield_board", 680, 40), *PINE), z=20)
        rim = s3d.at(s3d.material(s3d.tube("shield_rim", 720, 676, 44), *STEEL), z=18)
        umbo = s3d.at(s3d.material(s3d.dome("shield_umbo", 240, 110), *UMBO), z=60)
    grip = s3d.at(s3d.material(s3d.box("shield_grip_bar", 240, 24, 36), *STEEL), y=32, z=20)
    return s3d.assembly("rpg_shield_viking_round", board, rim, umbo, grip)
