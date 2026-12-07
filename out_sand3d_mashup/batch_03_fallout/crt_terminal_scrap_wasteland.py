"""Salvaged rusted-steel wasteland hacker CRT rig (580x520x1120mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6F4B38")
TRIM = ("painted_metal", "#3A3734")
SCREEN = ("light", "#4DFF6E")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 64, 520, 48), *DARK), x=-243, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 64, 520, 48), *DARK), x=243, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_body", 498, 384, 579), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.wedge("slanted_head", 580, 457, 493, top=218), *BODY), z=627))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 382, 16, 266), *SCREEN), y=-187, z=755, rx=-14))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=208, y=124, z=1100))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=208, y=124, z=1310))
    return s3d.assembly("crt_terminal_scrap_wasteland", *parts)
