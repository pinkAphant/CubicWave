"""sheet_fitted_queen — 1550x2060x250 mm fitted sheet shell for a queen mattress, skirt rim at z=0."""
import sand3d as s3d

W, D, H, T, CH = 1550, 2060, 250, 15, 20
FABRIC = ("fabric", "#EAE3D5")


def build():
    hb = H + CH - 15
    shell = s3d.box("fitted_shell", W, D, hb)
    shell = s3d.chamfer(shell, CH)
    cavity = s3d.at(s3d.box("cavity_tool", W - 2 * T, D - 2 * T, hb - T), z=T)
    shell = s3d.cut(shell, cavity)
    pleats = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = s3d.at(
                s3d.box("corner_pleat_tool", 75, 75, 95),
                x=sx * (W // 2 - 37), y=sy * (D // 2 - 37), z=0,
            )
            pleats.append(p)
    shell = s3d.cut(shell, *pleats)
    shell = s3d.material(shell, *FABRIC)
    return s3d.assembly("sheet_fitted_queen", shell)
