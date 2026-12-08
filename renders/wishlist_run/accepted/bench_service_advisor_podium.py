"""Auto-shop service writer stand-up desk with lockable drawer and binder shelf."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
STEEL = ("steel", "#343A40")
CHROME = ("chrome", "#D0D7DE")
PAPER = ("plastic", "#F2F2EE")


def build():
    parts = []
    # Base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("desk_plinth", 640, 500, 40), *STEEL), z=0))
    # Twin side legs
    for side, lx in [("left", -290), ("right", 290)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"desk_leg_{side}", 44, 44, 1020), *BLUE), x=lx, z=40))

    # Lower binder shelf
    parts.append(s3d.at(s3d.material(s3d.box("binder_shelf", 580, 420, 24), *BLUE), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("binder_stack", 220, 160, 140), *PAPER), x=-120, z=344))

    # Sloped steel lectern top (z=1060..1180)
    parts.append(s3d.at(s3d.material(s3d.box("lectern_top", 680, 540, 36), *BLUE), z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("lectern_lip", 640, 24, 48), *CHROME), y=-250, z=1096))
    parts.append(s3d.at(s3d.material(s3d.box("pen_tray", 140, 60, 20), *STEEL), x=220, y=-160, z=1096))

    # Lockable drawer under lectern top
    parts.append(s3d.at(s3d.material(s3d.box("lockable_drawer", 540, 420, 120), *BLUE), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_pull", 120, 18, 24), *CHROME), y=-216, z=968))

    return s3d.assembly("bench_service_advisor_podium", *parts)
