"""sheet_fitted_full — 1400x1930x240 mm fitted sheet shell for a full mattress, skirt rim at z=0."""
import sand3d as s3d

W, D, H, T, CH = 1400, 1930, 240, 15, 18
FABRIC = ("fabric", "#E4DDD0")


def build():
    hb = H
    shell = s3d.box("fitted_shell", W, D, hb)
    cavity = s3d.at(s3d.box("cavity_tool", W - 2 * T, D - 2 * T, H - 2 * T), z=T)
    shell = s3d.cut(shell, cavity)
    pleats = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = s3d.at(
                s3d.box("corner_pleat_tool", 70, 70, 90),
                x=sx * (W // 2 - 35), y=sy * (D // 2 - 35), z=0,
            )
            pleats.append(p)
    shell = s3d.cut(shell, *pleats)
    shell = s3d.chamfer(shell, CH)
    shell = s3d.material(shell, *FABRIC)
    return s3d.assembly("sheet_fitted_full", shell)
