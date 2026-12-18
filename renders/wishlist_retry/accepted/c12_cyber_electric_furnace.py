"""Electric violet and chrome industrial arc furnace with copper coils."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
COPPER = ("copper", "#D87A42")
ARC = ("light", "#80E9FF")
DARK = ("steel", "#25282E")

WIDTH = 750
DEPTH = 800
HEIGHT = 1300


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("furnace_plinth", WIDTH, DEPTH, 100), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arc_chamber", 650, 650, 900), *VIOLET), z=100))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_top_cap", 750, 750, 100), *CHROME), z=1000))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 220, 200), *CHROME), z=1100))
        for i, z in enumerate((250, 450, 650)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"copper_coil_{i}", 680, 40), *COPPER), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("control_box", 180, 120, 300), *CHROME), x=240, y=-370, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("arc_viewing_port", 260, 30, 180), *ARC), y=-335, z=500))
    return s3d.assembly("c12_cyber_electric_furnace", *parts)
