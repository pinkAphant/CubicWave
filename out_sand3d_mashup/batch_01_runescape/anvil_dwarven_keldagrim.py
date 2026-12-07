"""Keldagrim heavy block anvil with side tongs rack (860x480x860mm)."""
import sand3d as s3d

ANVIL_MAT = ('steel', '#525760')
BASE_MAT = ('oak', '#634328')
TRIM_MAT = ('copper', '#B86E3E')


def build():
    parts = []
    blk = s3d.chamfer(s3d.box("timber_block", 498, 480, 500), 12)
    parts.append(s3d.material(blk, *BASE_MAT))
    for i, bz in enumerate((90, 410)):
        strap = s3d.at(s3d.box("block_strap_%d" % i, 514, 496, 32), z=bz)
        parts.append(s3d.material(strap, *TRIM_MAT))
    rack = s3d.at(s3d.box("tongs_rack_bar", 260, 28, 28), y=-262, z=360)
    parts.append(s3d.material(rack, *TRIM_MAT))
    for i, tx in enumerate((-70, 50)):
        tong = s3d.at(s3d.box("hanging_tong_%d" % i, 24, 18, 220), x=tx, y=-268, z=170)
        parts.append(s3d.material(tong, *ANVIL_MAT))
    # Forged anvil body seated atop base at z=500
    anvil_foot = s3d.at(s3d.chamfer(s3d.box("anvil_foot", 420, 260, 80), 10), z=500)
    anvil_waist = s3d.at(s3d.chamfer(s3d.box("anvil_waist", 280, 170, 130), 12), z=580)
    face_raw = s3d.at(s3d.chamfer(s3d.box("anvil_face_raw", 480, 210, 150), 10), z=710)
    hardy = s3d.at(s3d.box("hardy_hole", 36, 36, 60), x=-165, z=815)
    pritchel = s3d.at(s3d.cylinder("pritchel_hole", 24, 60), x=-110, z=815)
    face = s3d.cut(face_raw, hardy, pritchel)
    parts.extend([s3d.material(anvil_foot, *ANVIL_MAT), s3d.material(anvil_waist, *ANVIL_MAT), s3d.material(face, *ANVIL_MAT)])
    with s3d.facets(16):
        horn = s3d.at(s3d.cone("anvil_horn", 140, 260, 24), x=230, z=785, ry=90)
        parts.append(s3d.material(horn, *ANVIL_MAT))
    heel = s3d.at(s3d.box("anvil_heel", 120, 180, 110), x=-270, z=750)
    parts.append(s3d.material(heel, *ANVIL_MAT))
    # Forging hammer resting on the anvil face
    h_head = s3d.at(s3d.chamfer(s3d.box("hammer_head", 110, 48, 48), 6), x=30, y=10, z=860, rz=24)
    h_handle = s3d.at(s3d.cylinder("hammer_handle", 26, 280), x=30, y=10, z=884, rx=90, rz=24)
    parts.extend([s3d.material(h_head, *TRIM_MAT), s3d.material(h_handle, *BASE_MAT)])
    return s3d.assembly("anvil_dwarven_keldagrim", *parts)
