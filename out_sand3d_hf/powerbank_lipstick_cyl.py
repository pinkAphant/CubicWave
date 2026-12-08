"""Compact cylindrical USB powerbank with anodized shell and recessed USB-A port."""
import sand3d as s3d

WIDTH = 24
DEPTH = 24
HEIGHT = 98
BODY_H = 88
BEZEL_H = 10

ALUMINIUM = ("aluminium", "#3E68A8")
CHROME = ("chrome", "#DCE2E8")
PORT = ("plastic", "#15181D")


def build():
    with s3d.facets(18):
        shell = s3d.at(s3d.material(s3d.cylinder("anodized_powerbank_shell", WIDTH, BODY_H), *ALUMINIUM), z=0)
        port_cutter = s3d.at(s3d.box("usb_a_cavity_tool", 12, 12, 12), y=-10, z=64)
        shell = s3d.cut(shell, port_cutter)
        bezel = s3d.at(s3d.material(s3d.cylinder("chrome_end_bezel", WIDTH, BEZEL_H), *CHROME), z=88)
    port_inner = s3d.at(s3d.material(s3d.box("usb_a_recess_interior", 8, 8, 8), *PORT), y=-7, z=66)
    return s3d.assembly("powerbank_lipstick_cyl", shell, bezel, port_inner)
