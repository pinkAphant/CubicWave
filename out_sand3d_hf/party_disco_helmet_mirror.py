import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 240, 260, 250
SHELL_D, SHELL_H, SHELL_Z = 222, 178, 72


def build():
    parts = []
    wood = ("oak", "#5c3a21")
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("display_base", 180, 18), *wood), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("display_pedestal", 54, 42), *wood), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("helmet_support_saddle", 220, 12), *wood), z=60))
        shell = s3d.dome("faceted_mirror_helmet_shell", SHELL_D, SHELL_H)
        cavity = s3d.at(s3d.dome("helmet_inner_cavity", 218, 174), z=-8)
        shell = s3d.cut(shell, cavity)
        parts.append(s3d.at(s3d.material(shell, "chrome", "#e2e8f0"), z=SHELL_Z))
        parts.append(s3d.at(s3d.material(s3d.box("retracted_smoked_visor", 174, 18, 60), "glass", "#181a1e"), y=-130, z=135))
        parts.append(s3d.at(s3d.material(s3d.box("helmet_chin_guard", 150, 32, 38), "chrome", "#e2e8f0"), y=-115, z=75))
    return s3d.assembly("party_disco_helmet_mirror", *parts)
