"""C12 3000x3000x150 mm square heritage paver sidewalk tile seated at z=0 (curb facing +X): 500 mm chamfered `rock` (#928e86) curb blocks along +X beside recessed grid-scored warm `rock` (#7b7770) flag pavers."""
import sand3d as s3d

CHALK = ("concrete", "#f2efe6")
ROCK = ("concrete", "#928e86")
FLAG = ("concrete", "#7b7770")

PIECE_META = {"no_collider": ["flag_pavers"]}


def build():
    curb = s3d.material(s3d.box("curb", 500, 3000, 150), *ROCK)
    curb = s3d.chamfer(curb, 12, "top side")
    curb = s3d.at(curb, x=1250, z=0)
    curb_image = s3d.at(s3d.copy(curb), x=-1250)

    pavers = s3d.material(s3d.box("flag_pavers", 2000, 2000, 120), *FLAG)
    pavers = s3d.chamfer(pavers, 8, "top side")
    pavers = s3d.at(pavers, z=0)

    # recess the grid joints into the paver tops
    joints = []
    for i in range(5):
        x = -750 + 250 * i
        joint = s3d.at(s3d.box("joint_x", 22, 2000, 14), x=x, z=106)
        joints.append(joint)
    for j in range(5):
        y = -750 + 250 * j
        joint = s3d.at(s3d.box("joint_y", 2000, 22, 14), y=y, z=106)
        joints.append(joint)
    pavers = s3d.cut(pavers, *joints)

    return s3d.assembly("c12_cobble_sidewalk_3x3", curb, curb_image, pavers)
