"""Lipped painted_metal rolling tray seated at z=0 with fitted magnetic snap cover lid."""
import sand3d as s3d

TRAY_DARK = ("painted_metal", "#2C3E50")
LID_TEAL = ("plastic", "#38A8B8")


def build():
    base_outer = s3d.chamfer(s3d.box("tray_base", 280, 180, 12), 4)
    base_cav = s3d.at(s3d.box("tray_cavity", 264, 164, 14), z=4)
    tray_base = s3d.at(s3d.material(s3d.cut(base_outer, base_cav), *TRAY_DARK), z=0)

    lid_outer = s3d.chamfer(s3d.box("lid_cover", 284, 184, 16), 4)
    lid_cav = s3d.at(s3d.box("lid_cavity", 268, 168, 14), z=-2)
    lid_cover = s3d.at(s3d.material(s3d.cut(lid_outer, lid_cav), *LID_TEAL), z=12)

    return s3d.assembly("rolling_tray_magnetic_lid", tray_base, lid_cover)
