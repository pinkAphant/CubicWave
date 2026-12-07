"""Vault-Tec standing blue-steel CRT pedestal terminal (620x540x1420mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#294D7A")
TRIM = ("painted_metal", "#D9B23B")
SCREEN = ("light", "#4BFF88")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_plinth", 620, 540, 70), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 471, 356, 753), *BODY), y=20, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("trim_collar", 533, 399, 44), *TRIM), y=10, z=801))
    parts.append(s3d.at(s3d.material(s3d.box("terminal_head", 582, 442, 597), *BODY), y=15, z=823))
    parts.append(s3d.at(s3d.material(s3d.box("crt_recess", 483, 26, 370), *DARK), y=-210, z=966))
    parts.append(s3d.at(s3d.material(s3d.box("crt_phosphor", 409, 14, 286), *SCREEN), y=-216, z=1008))
    parts.append(s3d.at(s3d.material(s3d.box("desk_shelf", 582, 180, 48), *TRIM), y=-248, z=807, rx=8))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-226, z=766))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=223, y=129, z=1400))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=223, y=129, z=1610))
    return s3d.assembly("crt_terminal_vault_pedestal", *parts)
