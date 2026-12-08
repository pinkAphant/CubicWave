"""Hardshell aerodynamic roof cargo box with hinged lid."""
import sand3d as s3d

WIDTH = 860
LENGTH = 1940
HEIGHT = 420
TRAY_H = 220
LID_H = 200

TRAY_MAT = ('plastic', '#383c42')
LID_MAT = ('glossy_plastic', '#26282c')
LATCH_MAT = ('chrome', '#c8d0d8')


def build():
    with s3d.facets(10):
        tray_outer = s3d.at(
            s3d.material(s3d.extrude('roof_box_tray', s3d.rect(WIDTH, LENGTH, chamfer=60), TRAY_H), *TRAY_MAT),
            z=0,
        )
        tray_cav = s3d.at(
            s3d.extrude('roof_box_tray_cavity', s3d.rect(WIDTH - 48, LENGTH - 48, chamfer=48), TRAY_H - 24),
            z=24,
        )
        tray = s3d.cut(tray_outer, tray_cav)

        lid_outer = s3d.at(
            s3d.material(s3d.extrude('roof_box_lid', s3d.rect(WIDTH, LENGTH, chamfer=60), LID_H), *LID_MAT),
            z=TRAY_H,
        )
        lid_cav = s3d.at(
            s3d.extrude('roof_box_lid_cavity', s3d.rect(WIDTH - 48, LENGTH - 48, chamfer=48), LID_H - 24),
            z=TRAY_H - 4,
        )
        lid = s3d.cut(lid_outer, lid_cav)

        latch = s3d.at(
            s3d.material(s3d.box('roof_box_latch', 24, 120, 60), *LATCH_MAT),
            x=WIDTH // 2 - 12,
            y=0,
            z=TRAY_H - 30,
        )

    lid_grp = s3d.group('roof_box_lid_group', lid, latch)
    s3d.joint('lid_hinge', lid_grp, on=s3d.bbox(tray, '+Y+Z'), kind='revolute', axis='X', range=(0, 90))

    return s3d.assembly('mod_aerodynamic_roof_box', tray, lid_grp)
