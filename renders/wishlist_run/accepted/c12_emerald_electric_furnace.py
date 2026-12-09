"""Rust C12 emerald skin electric furnace with copper coils and brass controls."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
COPPER = ("copper", "#B87333")
STEEL = ("steel", "#343A40")
EMBER = ("light", "#FF6B1A")

WIDTH = 750
DEPTH = 800
HEIGHT = 1300


def build():
    parts = []
    # Base plinth (z=0..120)
    plinth = s3d.at(s3d.material(s3d.box("furnace_plinth", WIDTH, DEPTH, 120), *STEEL), z=0)
    parts.append(plinth)

    # Main emerald furnace body (z=120..1080)
    body = s3d.at(s3d.material(s3d.box("furnace_body", WIDTH, DEPTH, 960), *EMERALD), z=120)
    parts.append(body)

    # Top brass cap & exhaust chimney (z=1080..1300)
    cap = s3d.at(s3d.material(s3d.box("furnace_cap", WIDTH, DEPTH, 60), *BRASS), z=1080)
    chimney = s3d.at(s3d.material(s3d.box("furnace_chimney", 220, 220, 160), *BRASS), x=180, y=180, z=1140)
    parts.extend([cap, chimney])

    # Front glowing ember hearth opening & brass grate bars
    hearth_cut = s3d.at(s3d.box("hearth_cut", 340, 160, 280), x=0, y=-380, z=240)
    body = s3d.cut(body, hearth_cut)
    ember = s3d.at(s3d.material(s3d.box("hearth_ember", 320, 20, 260), *EMBER), x=0, y=-320, z=250)
    parts.append(ember)
    for gx in (-100, 0, 100):
        bar = s3d.at(s3d.material(s3d.box(f"grate_bar_{gx}", 20, 24, 280), *BRASS), x=gx, y=-390, z=240)
        parts.append(bar)

    # Side copper induction coils (>=10 mm thick)
    with s3d.facets(8):
        for i, cz in enumerate((320, 560, 800)):
            coil = s3d.at(
                s3d.material(s3d.torus(f"copper_coil_{i}", 260, 24), *COPPER),
                x=360, y=0, z=cz, ry=90,
            )
            parts.append(coil)

    # Brass control box on side
    ctrl = s3d.at(s3d.material(s3d.box("control_box", 60, 220, 280), *BRASS), x=-400, y=-120, z=520)
    parts.append(ctrl)

    return s3d.assembly("c12_emerald_electric_furnace", *parts)
