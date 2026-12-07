"""Stylized low-poly heavy revolver game prop with rotating 8-facet cylinder."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4226")
STEEL = ("brushed_steel", "#7D8792")
DARK_STEEL = ("steel", "#343B42")
BRASS = ("brass", "#C99E44")
ACCENT = ("painted_metal", "#E0522A")


def build():
    parts = []

    # Flared walnut grip heel seated squarely at z=0
    grip_heel = s3d.at(
        s3d.material(s3d.box("revolver_grip_heel", 34, 46, 14), *WALNUT),
        y=72,
        z=0,
    )
    grip_body = s3d.at(
        s3d.material(s3d.box("revolver_grip_body", 32, 38, 84), *WALNUT),
        y=66,
        z=10,
        rx=-20,
    )
    parts.extend([grip_heel, grip_body])

    # Main wheelgun frame: backstrap, lower frame, top strap, front yoke pillar
    frame_rear = s3d.at(
        s3d.material(s3d.box("revolver_frame_rear", 28, 48, 56), *STEEL),
        y=34,
        z=78,
    )
    frame_bottom = s3d.at(
        s3d.material(s3d.box("revolver_frame_bottom", 26, 78, 18), *STEEL),
        y=-18,
        z=78,
    )
    frame_top = s3d.at(
        s3d.material(s3d.box("revolver_frame_top", 26, 92, 14), *STEEL),
        y=-12,
        z=134,
    )
    frame_front = s3d.at(
        s3d.material(s3d.box("revolver_frame_front", 28, 22, 68), *STEEL),
        y=-58,
        z=78,
    )
    parts.extend([frame_rear, frame_bottom, frame_top, frame_front])

    # Trigger guard & trigger
    guard_low = s3d.at(
        s3d.material(s3d.box("revolver_guard_low", 14, 44, 6), *STEEL),
        y=10,
        z=54,
    )
    guard_front = s3d.at(
        s3d.material(s3d.box("revolver_guard_front", 14, 8, 26), *STEEL),
        y=-10,
        z=56,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("revolver_trigger", 8, 10, 20), *DARK_STEEL),
        y=12,
        z=62,
        rx=18,
    )
    parts.extend([guard_low, guard_front, trigger])

    # Rotating 8-facet cylinder with brass cartridge rims on revolute joint
    with s3d.facets(8):
        drum = s3d.at(
            s3d.material(s3d.cylinder("revolver_cylinder", 44, 54), *DARK_STEEL),
            y=-16,
            z=114,
            rx=90,
        )
        axis_rod = s3d.at(
            s3d.material(s3d.cylinder("revolver_center_pin", 12, 64), *STEEL),
            y=-11,
            z=114,
            rx=90,
        )
        brass_ring = s3d.at(
            s3d.material(s3d.cylinder("revolver_cartridge_rims", 36, 6), *BRASS),
            y=10,
            z=114,
            rx=90,
        )
    cyl_group = s3d.group("revolver_cyl_group", drum, axis_rod, brass_ring)
    parts.append(
        s3d.joint(
            "cylinder_spin",
            cyl_group,
            on=s3d.bbox(frame_front, "+Y"),
            kind="revolute",
            axis="-Y",
            range=(0, 360),
        )
    )

    # Heavy ribbed barrel + full underlug shroud extending to y=-220
    with s3d.facets(8):
        barrel = s3d.at(
            s3d.material(s3d.tube("revolver_barrel", 26, 12, 158), *STEEL),
            y=-64,
            z=124,
            rx=90,
        )
        ejector_rod = s3d.at(
            s3d.material(s3d.cylinder("revolver_ejector_rod", 10, 118), *DARK_STEEL),
            y=-66,
            z=102,
            rx=90,
        )
    underlug = s3d.at(
        s3d.material(s3d.box("revolver_underlug", 22, 152, 26), *STEEL),
        y=-140,
        z=96,
    )
    top_rib = s3d.at(
        s3d.material(s3d.box("revolver_top_rib", 16, 154, 10), *DARK_STEEL),
        y=-140,
        z=136,
    )
    front_sight = s3d.at(
        s3d.material(s3d.wedge("revolver_front_sight", 6, 18, 12), *ACCENT),
        y=-208,
        z=145,
        rz=180,
    )
    rear_sight = s3d.at(
        s3d.material(s3d.box("revolver_rear_sight", 16, 12, 8), *DARK_STEEL),
        y=40,
        z=146,
    )
    hammer = s3d.at(
        s3d.material(s3d.box("revolver_hammer", 10, 18, 22), *DARK_STEEL),
        y=58,
        z=124,
        rx=-28,
    )
    parts.extend([barrel, ejector_rod, underlug, top_rib, front_sight, rear_sight, hammer])

    return s3d.assembly("armory_revolver", *parts)
