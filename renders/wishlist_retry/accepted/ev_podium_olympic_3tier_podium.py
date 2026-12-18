"""Stylized low-poly 1st-2nd-3rd victory podium with side trim and numeral plates."""
import sand3d as s3d

WHITE = ("painted_metal", "#F2EDE2")
BLUE = ("painted_metal", "#265898")
MAT = ("rubber", "#23262C")
GOLD = ("painted_metal", "#E0B43E")
SILVER = ("painted_metal", "#C4CCD4")
BRONZE = ("painted_metal", "#B87342")


def build():
    parts = []
    # 2nd place (left, 600x800x520)
    parts.append(s3d.material(s3d.box("podium_2nd", 600, 800, 520), *WHITE))
    parts.append(s3d.at(s3d.material(s3d.box("mat_2nd", 560, 760, 24), *MAT), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("trim_2nd", 580, 20, 480), *BLUE), y=-400, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("plate_2nd", 160, 20, 160), *SILVER), y=-410, z=180))

    # 1st place (center, 750x800x780)
    parts.append(s3d.at(s3d.material(s3d.box("podium_1st", 750, 800, 780), *WHITE), x=675))
    parts.append(s3d.at(s3d.material(s3d.box("mat_1st", 710, 760, 24), *MAT), x=675, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("trim_1st", 730, 20, 740), *BLUE), x=675, y=-400, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("plate_1st", 180, 20, 180), *GOLD), x=675, y=-410, z=280))

    # 3rd place (right, 600x800x360)
    parts.append(s3d.at(s3d.material(s3d.box("podium_3rd", 600, 800, 360), *WHITE), x=1350))
    parts.append(s3d.at(s3d.material(s3d.box("mat_3rd", 560, 760, 24), *MAT), x=1350, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("trim_3rd", 580, 20, 320), *BLUE), x=1350, y=-400, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("plate_3rd", 160, 20, 160), *BRONZE), x=1350, y=-410, z=100))

    return s3d.assembly("ev_podium_olympic_3tier_podium", *parts)
