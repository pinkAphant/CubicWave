"""Stylized low-poly 45-degree stage floor wedge monitor with recessed handles."""
import sand3d as s3d

CAB = ("painted_metal", "#1D2024")
STEEL = ("steel", "#2E3238")
GRILLE = ("painted_metal", "#141619")
RUBBER = ("rubber", "#141618")


def build():
    parts = []
    # 45-degree wedge cabinet (680 x 460 x 380)
    wedge_prof = s3d.poly([(-230, 0), (230, 0), (230, 380), (-230, 120)])
    wedge = s3d.extrude("wedge_cabinet", wedge_prof, 680)
    wedge = s3d.at(wedge, x=-340, y=0, z=0, rx=90, rz=90)
    parts.append(s3d.material(wedge, *CAB))

    # Angled steel mesh face on the 45-degree slope
    grille = s3d.at(s3d.box("mesh_face", 620, 14, 260), y=-150, z=150, rx=45)
    parts.append(s3d.material(grille, *STEEL))

    # Twin recessed side handles
    with s3d.facets(8):
        for side, hx in [("left", -346), ("right", 346)]:
            handle = s3d.at(s3d.cylinder(f"handle_{side}", 24, 140), x=hx, y=0, z=120)
            parts.append(s3d.material(handle, *RUBBER))

    return s3d.assembly("ev_line_array_floor_wedge_monitor", *parts)
