"""Blast furnace industrial anvil on riveted steel frame (960x520x900mm)."""
import sand3d as s3d

ANVIL_MAT = ('steel', '#3A3E44')
BASE_MAT = ('painted_metal', '#484D54')
TRIM_MAT = ('brass', '#C7983E')


def build():
    parts = []
    plate = s3d.box("frame_base_plate", 652, 520, 36)
    top_plate = s3d.at(s3d.box("frame_top_plate", 595, 500, 36), z=504)
    parts.extend([s3d.material(plate, *BASE_MAT), s3d.material(top_plate, *BASE_MAT)])
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        col = s3d.at(s3d.box("frame_leg_%d" % i, 56, 56, 468), x=sx * 230, y=sy * 200, z=36)
        parts.append(s3d.material(col, *BASE_MAT))
    # Forged anvil body seated atop base at z=540
    anvil_foot = s3d.at(s3d.chamfer(s3d.box("anvil_foot", 420, 260, 80), 10), z=540)
    anvil_waist = s3d.at(s3d.chamfer(s3d.box("anvil_waist", 280, 170, 130), 12), z=620)
    face_raw = s3d.at(s3d.chamfer(s3d.box("anvil_face_raw", 480, 210, 150), 10), z=750)
    hardy = s3d.at(s3d.box("hardy_hole", 36, 36, 60), x=-165, z=855)
    pritchel = s3d.at(s3d.cylinder("pritchel_hole", 24, 60), x=-110, z=855)
    face = s3d.cut(face_raw, hardy, pritchel)
    parts.extend([s3d.material(anvil_foot, *ANVIL_MAT), s3d.material(anvil_waist, *ANVIL_MAT), s3d.material(face, *ANVIL_MAT)])
    with s3d.facets(16):
        horn = s3d.at(s3d.cone("anvil_horn", 140, 310, 24), x=230, z=825, ry=90)
        parts.append(s3d.material(horn, *ANVIL_MAT))
    heel = s3d.at(s3d.box("anvil_heel", 120, 180, 110), x=-270, z=790)
    parts.append(s3d.material(heel, *ANVIL_MAT))
    # Forging hammer resting on the anvil face
    h_head = s3d.at(s3d.chamfer(s3d.box("hammer_head", 110, 48, 48), 6), x=30, y=10, z=900, rz=24)
    h_handle = s3d.at(s3d.cylinder("hammer_handle", 26, 280), x=30, y=10, z=924, rx=90, rz=24)
    parts.extend([s3d.material(h_head, *TRIM_MAT), s3d.material(h_handle, *BASE_MAT)])
    return s3d.assembly("anvil_blast_furnace", *parts)
