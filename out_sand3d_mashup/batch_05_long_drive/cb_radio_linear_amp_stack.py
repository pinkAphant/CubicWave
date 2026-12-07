"""Stacked mobile CB transceiver bolted atop a finned aluminum linear power amplifier (215x240x155 mm)."""
import sand3d as s3d

AMP_BLU = ("painted_metal", "#2A4B6C")
FIN_ALU = ("aluminium", "#9DA4AA")
CB_BLK = ("painted_metal", "#24262A")
RED = ("light", "#FF3828")


def build():
    parts = []
    # Lower linear amplifier with top aluminum cooling fins
    parts.append(s3d.material(s3d.box("amp_body", 210, 235, 68), *AMP_BLU))
    for fx in range(-84, 85, 24):
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_{fx}", 10, 220, 22), *FIN_ALU), x=fx, z=68))
    # Upper CB unit stacked on top
    parts.append(s3d.at(s3d.material(s3d.box("cb_top", 185, 210, 62), *CB_BLK), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("tx_led", 22, 8, 16), *RED), x=-62, y=-120, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("ch_led", 44, 8, 22), *RED), x=-40, y=-107, z=112))
    asm = s3d.assembly("cb_radio_linear_amp_stack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
