"""Stylized low-poly 45-degree stage floor wedge monitor."""
import sand3d as s3d

CAB = ("painted_metal", "#1d2024")
MESH = ("steel", "#2e3238")
TRIM = ("painted_metal", "#383e46")


def build():
    parts = []
    # 45-degree wedge cabinet (680 x 460 x 380)
    wedge_prof = s3d.poly([(-230, 0), (230, 0), (230, 380), (-230, 120)])
    wedge = s3d.extrude("wedge_cabinet", wedge_prof, 680)
    wedge = s3d.at(wedge, rx=90, rz=90, x=-340)
    parts.append(s3d.material(wedge, *CAB))

    # Angled steel mesh face on the 45-degree slope
    mesh_face = s3d.at(s3d.box("mesh_face", 620, 16, 320), y=-120, z=120, rx=45)
    parts.append(s3d.material(mesh_face, *MESH))

    # Twin recessed side handles
    for side in (-1, 1):
        handle = s3d.at(s3d.box(f"side_handle_{side}", 16, 140, 24), x=side * 332, y=40, z=140)
        parts.append(s3d.material(handle, *TRIM))

    return s3d.assembly("ev_line_array_floor_wedge_monitor", *parts)
