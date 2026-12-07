"""Bronze smithing anvil on rough oak log stump (780x420x820mm)."""
import sand3d as s3d

ANVIL_MAT = ('copper', '#9C6B3C')
BASE_MAT = ('oak', '#6E4B2A')
TRIM_MAT = ('steel', '#3B3F46')


def build():
    parts = []
    with s3d.facets(16):
        stump = s3d.cylinder("timber_stump", 420, 460)
        parts.append(s3d.material(stump, *BASE_MAT))
        band = s3d.at(s3d.tube("stump_iron_band", 434, 418, 36), z=380)
        parts.append(s3d.material(band, *TRIM_MAT))
    # Forged anvil body seated atop base at z=460
    anvil_foot = s3d.at(s3d.chamfer(s3d.box("anvil_foot", 420, 260, 80), 10), z=460)
    anvil_waist = s3d.at(s3d.chamfer(s3d.box("anvil_waist", 280, 170, 130), 12), z=540)
    face_raw = s3d.at(s3d.chamfer(s3d.box("anvil_face_raw", 480, 210, 150), 10), z=670)
    hardy = s3d.at(s3d.box("hardy_hole", 36, 36, 60), x=-165, z=775)
    pritchel = s3d.at(s3d.cylinder("pritchel_hole", 24, 60), x=-110, z=775)
    face = s3d.cut(face_raw, hardy, pritchel)
    parts.extend([s3d.material(anvil_foot, *ANVIL_MAT), s3d.material(anvil_waist, *ANVIL_MAT), s3d.material(face, *ANVIL_MAT)])
    with s3d.facets(16):
        horn = s3d.at(s3d.cone("anvil_horn", 140, 240, 24), x=230, z=745, ry=90)
        parts.append(s3d.material(horn, *ANVIL_MAT))
    heel = s3d.at(s3d.box("anvil_heel", 120, 180, 110), x=-270, z=710)
    parts.append(s3d.material(heel, *ANVIL_MAT))
    # Forging hammer resting on the anvil face
    h_head = s3d.at(s3d.chamfer(s3d.box("hammer_head", 110, 48, 48), 6), x=30, y=10, z=820, rz=24)
    h_handle = s3d.at(s3d.cylinder("hammer_handle", 26, 280), x=30, y=10, z=844, rx=90, rz=24)
    parts.extend([s3d.material(h_head, *TRIM_MAT), s3d.material(h_handle, *BASE_MAT)])
    return s3d.assembly("anvil_bronze_lumbridge", *parts)
