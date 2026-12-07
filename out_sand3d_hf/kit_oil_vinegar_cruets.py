"""Oil and vinegar cruet pair in steel caddy 156x86x260 mm."""
import sand3d as s3d

GLASS = ("glass", "#D3EAE6")
OIL = ("water", "#C9A638")
VINEGAR = ("water", "#4A2C17")
BRASS = ("brass", "#D8AA4B")
STEEL = ("brushed_steel", "#BEC4CA")


def _cruet(name, cx, liquid):
    parts = []
    # tapered square glass body via loft
    bot = s3d.at(s3d.rect(64, 64), x=cx, z=4)
    top = s3d.at(s3d.rect(48, 48), x=cx, z=194)
    body = s3d.material(s3d.loft(name + "_square_glass_body", bot, top), *GLASS)
    core = s3d.material(s3d.box(name + "_liquid_core", 46, 46, 150), *liquid)
    core = s3d.at(core, cx, 0, 6)
    parts += [body, core]
    with s3d.facets(8):
        neck = s3d.material(s3d.cylinder(name + "_neck", 30, 36), *GLASS)
        neck = s3d.at(neck, cx, 0, 194)
        spout = s3d.material(s3d.cone(name + "_brass_spout", 26, 34, d2=16), *BRASS)
        spout = s3d.at(spout, cx, 0, 226, rx=20)
    parts += [neck, spout]
    return parts


def build():
    parts = []
    parts += _cruet("olive_oil_cruet", -40, OIL)
    parts += _cruet("balsamic_cruet", 40, VINEGAR)
    # compact brushed-steel caddy tray + arched handle rail
    tray = s3d.material(s3d.box("caddy_base_tray", 156, 86, 10), *STEEL)
    tray = s3d.at(tray, z=0)
    parts.append(tray)
    with s3d.facets(8):
        rail = s3d.material(
            s3d.wire("caddy_handle_rail",
                     [(-68, -30, 42), (-68, -30, 150), (68, -30, 150), (68, -30, 42)], 10, fillet=10),
            *STEEL)
    parts.append(rail)
    return s3d.assembly("kit_oil_vinegar_cruets", *parts)
