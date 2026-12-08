"""Rustic wood perpetual Days Until Christmas blocks with holly sprig."""
import sand3d as s3d

TRAY = ("painted_metal", "#B82525")
OAK = ("oak", "#FAF7F2")
HOLLY = ("plastic", "#215732")
BERRY = ("glossy_plastic", "#D42626")


def build():
    parts = []
    # Painted metal tray stand (210 x 85 x 18 at z=0)
    tray = s3d.at(s3d.material(s3d.box("countdown_tray", 210, 85, 18), *TRAY), z=0)
    parts.append(tray)

    # Two numbered oak cubes (48 x 48 x 48 at z=18)
    cube_l = s3d.at(s3d.material(s3d.box("countdown_cube_left", 48, 48, 48), *OAK), x=-42, z=18)
    cube_r = s3d.at(s3d.material(s3d.box("countdown_cube_right", 48, 48, 48), *OAK), x=18, z=18)
    parts.extend([cube_l, cube_r])

    # Reversible month bar across the front (z=18..34)
    month_bar = s3d.at(s3d.material(s3d.box("countdown_month_bar", 140, 14, 16), *OAK), y=-32, z=18)
    parts.append(month_bar)

    # Holly sprig with 3 red berries on the right (reaches x=105, y=42, z=165)
    with s3d.facets(8):
        sprig_stem = s3d.at(s3d.material(s3d.cylinder("holly_sprig_stem", 10, 120), *HOLLY), x=72, y=10, z=18)
        leaf_1 = s3d.at(s3d.material(s3d.sphere("holly_leaf_1", 34), *HOLLY), x=72, y=10, z=118)
        leaf_2 = s3d.at(s3d.material(s3d.sphere("holly_leaf_2", 28), *HOLLY), x=88, y=22, z=132)
        berry_1 = s3d.at(s3d.material(s3d.sphere("holly_berry_1", 16), *BERRY), x=62, y=-4, z=142)
        berry_2 = s3d.at(s3d.material(s3d.sphere("holly_berry_2", 16), *BERRY), x=82, y=-4, z=142)
        berry_3 = s3d.at(s3d.material(s3d.sphere("holly_berry_3", 16), *BERRY), x=72, y=2, z=149)
        parts.extend([sprig_stem, leaf_1, leaf_2, berry_1, berry_2, berry_3])

    return s3d.assembly("xmas_countdown_blocks_wood", *parts)
