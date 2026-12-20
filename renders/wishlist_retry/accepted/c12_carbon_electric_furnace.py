"""Woven carbon and anodized red industrial electric arc furnace."""
import sand3d as s3d

WIDTH = 750
DEPTH = 800
HEIGHT = 1300
CARBON = ("painted_metal", "#1e2024")
RED = ("painted_metal", "#d92b2b")
COPPER = ("copper", "#c47a42")
STEEL = ("steel", "#343a40")
GLASS = ("glass", "#75d9ff")
LIGHT = ("light", "#ff6b35")

PIECE_META = {"colliderMode": "box", "mass_kg": {"root": 180.0}}


def build():
    parts = []
    plinth = s3d.material(s3d.box("furnace_plinth", WIDTH, DEPTH, 120), *STEEL)
    parts.append(s3d.at(plinth, z=0))
    with s3d.facets(8):
        body = s3d.material(s3d.cylinder("woven_carbon_body", 680, 900), *CARBON)
        parts.append(s3d.at(body, z=120))
        for i, z in enumerate((280, 560, 840)):
            coil = s3d.material(s3d.torus(f"copper_coil_{i}", 680, 32), *COPPER)
            parts.append(s3d.at(coil, z=z))
        cap = s3d.material(s3d.cylinder("anodized_red_cap", 750, 100), *RED)
        parts.append(s3d.at(cap, z=1020))
        chimney = s3d.material(s3d.cylinder("exhaust_stack", 220, 180), *STEEL)
        parts.append(s3d.at(chimney, z=1120))
        port = s3d.material(s3d.cylinder("viewing_port", 220, 30), *GLASS)
        parts.append(s3d.at(port, y=-340, z=620, rx=90))
        arc = s3d.material(s3d.sphere("arc_light", 100), *LIGHT)
        parts.append(s3d.at(arc, y=-350, z=620))
    panel = s3d.material(s3d.box("control_box", 180, 100, 260), *RED)
    parts.append(s3d.at(panel, x=285, z=420))
    return s3d.assembly("c12_carbon_electric_furnace", *parts)
