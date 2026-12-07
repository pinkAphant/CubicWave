"""Banquet turkey platter with lifting brass cloche dome (480x480x340mm)."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
CERAMIC = ("ceramic", "#A45A22")
BRASS = ("brass", "#D6A83A")
PINE = ("pine", "#E8DEC8")


def build():
    with s3d.facets(8):
        # Circular chrome serving tray seated at z=0
        tray_base = s3d.at(s3d.material(s3d.cylinder("platter_tray_base", 480, 18), *CHROME), z=0)

        # Roast turkey inside the tray
        turkey_body = s3d.at(s3d.material(s3d.sphere("roast_turkey_body", 170), *CERAMIC), z=18)
        drum_l = s3d.at(s3d.material(s3d.cone("turkey_drumstick_l", 56, 110, d2=26), *CERAMIC), x=-76, y=-20, z=48, ry=-35)
        drum_r = s3d.at(s3d.material(s3d.cone("turkey_drumstick_r", 56, 110, d2=26), *CERAMIC), x=76, y=-20, z=48, ry=35)
        frill_l = s3d.at(s3d.material(s3d.cylinder("drum_frill_l", 36, 22), *PINE), x=-122, y=-20, z=132, ry=-35)
        frill_r = s3d.at(s3d.material(s3d.cylinder("drum_frill_r", 36, 22), *PINE), x=122, y=-20, z=132, ry=35)

        # Hollow revolved brass cloche dome shell (wall thickness 12 mm)
        cloche_prof = s3d.poly([
            (190, 0), (202, 0), (202, 90), (170, 180), (96, 240), (18, 256),
            (0, 256), (0, 244), (88, 228), (158, 170), (190, 86),
        ])
        cloche_shell = s3d.at(s3d.material(s3d.revolve("brass_cloche_dome", cloche_prof), *BRASS), z=18)
        cloche_knob = s3d.at(s3d.material(s3d.sphere("cloche_handle_knob", 70), *BRASS), z=270)

    cloche_grp = s3d.group("cloche_cover_group", cloche_shell, cloche_knob)
    s3d.joint("dome_lift", cloche_grp, on=s3d.bbox(tray_base, "+Z"), kind="prismatic", axis="Z", range=(0, 220))

    return s3d.assembly(
        "sd_turkey_platter_brass_dome_banquet",
        tray_base, turkey_body, drum_l, drum_r, frill_l, frill_r, cloche_grp,
    )
