"""Adamantite dwarven anvil with heavy forged iron tripod base (900x500x890mm)."""
import sand3d as s3d

ANVIL_MAT = ('painted_metal', '#3E6B4C')
BASE_MAT = ('steel', '#34383E')
TRIM_MAT = ('brass', '#D1A648')


def build():
    parts = []
    with s3d.facets(12):
        hub = s3d.at(s3d.cylinder("tripod_hub", 260, 90), z=440)
        parts.append(s3d.material(hub, *BASE_MAT))
        for i, ang in enumerate((0, 120, 240)):
            leg = s3d.at(s3d.cylinder("tripod_leg_%d" % i, 64, 540), x=0, y=150, z=10, rx=-14, rz=ang)
            foot_pad = s3d.at(s3d.cylinder("tripod_foot_%d" % i, 96, 20), x=0, y=150, z=0, rz=ang)
            parts.extend([s3d.material(leg, *BASE_MAT), s3d.material(foot_pad, *BASE_MAT)])
    # Forged anvil body seated atop base at z=530
    anvil_foot = s3d.at(s3d.chamfer(s3d.box("anvil_foot", 420, 260, 80), 10), z=530)
    anvil_waist = s3d.at(s3d.chamfer(s3d.box("anvil_waist", 280, 170, 130), 12), z=610)
    face_raw = s3d.at(s3d.chamfer(s3d.box("anvil_face_raw", 480, 210, 150), 10), z=740)
    hardy = s3d.at(s3d.box("hardy_hole", 36, 36, 60), x=-165, z=845)
    pritchel = s3d.at(s3d.cylinder("pritchel_hole", 24, 60), x=-110, z=845)
    face = s3d.cut(face_raw, hardy, pritchel)
    parts.extend([s3d.material(anvil_foot, *ANVIL_MAT), s3d.material(anvil_waist, *ANVIL_MAT), s3d.material(face, *ANVIL_MAT)])
    with s3d.facets(16):
        horn = s3d.at(s3d.cone("anvil_horn", 140, 280, 24), x=230, z=815, ry=90)
        parts.append(s3d.material(horn, *ANVIL_MAT))
    heel = s3d.at(s3d.box("anvil_heel", 120, 180, 110), x=-270, z=780)
    parts.append(s3d.material(heel, *ANVIL_MAT))
    # Forging hammer resting on the anvil face
    h_head = s3d.at(s3d.chamfer(s3d.box("hammer_head", 110, 48, 48), 6), x=30, y=10, z=890, rz=24)
    h_handle = s3d.at(s3d.cylinder("hammer_handle", 26, 280), x=30, y=10, z=914, rx=90, rz=24)
    parts.extend([s3d.material(h_head, *TRIM_MAT), s3d.material(h_handle, *BASE_MAT)])
    return s3d.assembly("anvil_adamant_dwarven", *parts)
