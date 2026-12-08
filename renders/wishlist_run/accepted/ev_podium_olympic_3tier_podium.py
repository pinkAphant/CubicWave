"""Stylized low-poly 1st-2nd-3rd Olympic victory podium with side trim and numeral plates."""
import sand3d as s3d

CREAM = ("painted_metal", "#F2EDE2")
BLUE = ("painted_metal", "#265898")
MAT = ("rubber", "#22252A")
GOLD = ("painted_metal", "#E0B43E")
SILVER = ("painted_metal", "#C4CCD4")
BRONZE = ("painted_metal", "#B87342")


def build():
    parts = []
    # 2nd place (left, 600x880x520)
    parts.append(s3d.at(s3d.material(s3d.box("podium_2nd", 600, 880, 520), *BLUE), x=-825, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mat_2nd", 560, 840, 24), *MAT), x=-825, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("plate_2nd", 140, 20, 140), *SILVER), x=-825, y=-446, z=220))

    # 1st place (center, 750x880x780)
    parts.append(s3d.at(s3d.material(s3d.box("podium_1st", 750, 880, 780), *CREAM), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mat_1st", 710, 840, 24), *MAT), x=0, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("plate_1st", 160, 20, 160), *GOLD), x=0, y=-446, z=320))

    # 3rd place (right, 600x880x360)
    parts.append(s3d.at(s3d.material(s3d.box("podium_3rd", 600, 880, 360), *BLUE), x=825, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("mat_3rd", 560, 840, 24), *MAT), x=825, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("plate_3rd", 140, 20, 140), *BRONZE), x=825, y=-446, z=140))

    return s3d.assembly("ev_podium_olympic_3tier_podium", *parts)
