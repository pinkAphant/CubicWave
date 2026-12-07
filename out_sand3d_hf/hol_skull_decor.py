"""Chunky faceted Kolmo decorative ivory ceramic shelf skull seated flat at z=0."""
import sand3d as s3d

IVORY = ("ceramic", "#EAE3D2")
CHARCOAL = ("ceramic", "#1E2025")


def build():
    parts = []
    # Jaw block seated flat at z=0 (z = 0..52)
    jaw = s3d.at(s3d.material(s3d.box("jaw_block", 104, 132, 52), *IVORY), y=-28, z=0)
    parts.append(jaw)

    # Notched upper-and-lower teeth blocks on front of jaw (y = -94)
    for i, tx in enumerate((-30, -10, 10, 30)):
        tooth = s3d.material(s3d.box(f"tooth_col_{i+1}", 14, 12, 34), *IVORY)
        parts.append(s3d.at(tooth, x=tx, y=-96, z=10))

    # Blocky face / cheekbones with deeply cut eye orbits & nasal cavity (z = 52..118)
    face_host = s3d.at(s3d.material(s3d.box("face_block", 144, 176, 66), *IVORY), y=-12, z=52)
    eye_cut_l = s3d.at(s3d.box("eye_cut_l", 36, 44, 34), x=-34, y=-86, z=78)
    eye_cut_r = s3d.at(s3d.box("eye_cut_r", 36, 44, 34), x=34, y=-86, z=78)
    nose_cut = s3d.at(s3d.wedge("nose_cut", 26, 40, 32, top=0), y=-88, z=54, rz=180)
    face_carved = s3d.cut(face_host, eye_cut_l, eye_cut_r, nose_cut)
    parts.append(face_carved)

    # Dark charcoal recessed eye & nose backing inserts anchored into back wall and flush at front
    parts.append(s3d.at(s3d.material(s3d.box("eye_socket_l", 34, 42, 32), *CHARCOAL), x=-34, y=-82, z=79))
    parts.append(s3d.at(s3d.material(s3d.box("eye_socket_r", 34, 42, 32), *CHARCOAL), x=34, y=-82, z=79))
    parts.append(s3d.at(s3d.material(s3d.box("nasal_socket", 24, 36, 28), *CHARCOAL), y=-84, z=56))

    # Bulbous 12-gon cranium dome (z = 108..190)
    with s3d.facets(12):
        s0 = s3d.at(s3d.ellipse(138, 176), z=0)
        s1 = s3d.at(s3d.ellipse(158, 206), z=26)
        s2 = s3d.at(s3d.ellipse(140, 182), z=58)
        s3 = s3d.at(s3d.ellipse(84, 108), z=82)
        cranium = s3d.material(s3d.loft("cranium_dome", s0, s1, s2, s3), *IVORY)
        parts.append(s3d.at(cranium, y=-1, z=108))

    return s3d.assembly("hol_skull_decor", *parts)
