"""Steel smithing anvil on chamfered stone plinth (880x460x880mm)."""
import sand3d as s3d

ANVIL_MAT = ('brushed_steel', '#7D8590')
BASE_MAT = ('rock', '#70747A')
TRIM_MAT = ('brass', '#C49E48')


def build():
    parts = []
    foot = s3d.chamfer(s3d.box("stone_foot", 580, 500, 120), 14)
    ped = s3d.at(s3d.chamfer(s3d.box("stone_pedestal", 492, 440, 400), 10), z=120)
    parts.extend([s3d.material(foot, *BASE_MAT), s3d.material(ped, *BASE_MAT)])
    # Forged anvil body seated atop base at z=520
    anvil_foot = s3d.at(s3d.chamfer(s3d.box("anvil_foot", 420, 260, 80), 10), z=520)
    anvil_waist = s3d.at(s3d.chamfer(s3d.box("anvil_waist", 280, 170, 130), 12), z=600)
    face_raw = s3d.at(s3d.chamfer(s3d.box("anvil_face_raw", 480, 210, 150), 10), z=730)
    hardy = s3d.at(s3d.box("hardy_hole", 36, 36, 60), x=-165, z=835)
    pritchel = s3d.at(s3d.cylinder("pritchel_hole", 24, 60), x=-110, z=835)
    face = s3d.cut(face_raw, hardy, pritchel)
    parts.extend([s3d.material(anvil_foot, *ANVIL_MAT), s3d.material(anvil_waist, *ANVIL_MAT), s3d.material(face, *ANVIL_MAT)])
    with s3d.facets(16):
        horn = s3d.at(s3d.cone("anvil_horn", 140, 290, 24), x=230, z=805, ry=90)
        parts.append(s3d.material(horn, *ANVIL_MAT))
    heel = s3d.at(s3d.box("anvil_heel", 120, 180, 110), x=-270, z=770)
    parts.append(s3d.material(heel, *ANVIL_MAT))
    # Forging hammer resting on the anvil face
    h_head = s3d.at(s3d.chamfer(s3d.box("hammer_head", 110, 48, 48), 6), x=30, y=10, z=880, rz=24)
    h_handle = s3d.at(s3d.cylinder("hammer_handle", 26, 280), x=30, y=10, z=904, rx=90, rz=24)
    parts.extend([s3d.material(h_head, *TRIM_MAT), s3d.material(h_handle, *BASE_MAT)])
    return s3d.assembly("anvil_steel_falador", *parts)
