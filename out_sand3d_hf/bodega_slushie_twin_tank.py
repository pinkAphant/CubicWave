"""bodega_slushie_twin_tank — 440x520x780 mm countertop twin-tank frozen slushie dispenser."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C2C8CE")
BLACK = ("plastic", "#24282C")
GLASS = ("glass", "#E6F4F8")
RED = ("foam", "#E63946")
BLUE = ("foam", "#1D8CF8")
WHITE = ("plastic", "#F0F2F4")


def build():
    parts = []
    # base 440x520x280 with notched front-bottom tray pocket and side vent slots
    base = s3d.at(s3d.box("compressor_base", 440, 520, 280), z=0)
    tray_notch = s3d.at(s3d.box("tray_notch_cut", 400, 50, 44), y=-235, z=4)
    inner_void = s3d.at(s3d.box("base_inner_void_cut", 400, 480, 200), y=20, z=40)
    for sx, tag in ((-1, "l"), (1, "r")):
        for i in range(4):
            vent = s3d.at(s3d.box(f"vent_cut_{tag}_{i}", 30, 240, 26), x=sx * 222, y=20, z=90 + i * 44)
            base = s3d.cut(base, vent)
    base = s3d.cut(base, tray_notch, inner_void)
    parts.append(s3d.material(base, *BLACK))
    # drip tray recessed into the notch, closed by a stainless grate
    tray = s3d.at(s3d.box("drip_tray", 380, 40, 36), y=-228, z=4)
    parts.append(s3d.material(tray, *BLACK))
    grate = s3d.at(s3d.box("drip_grate", 360, 40, 8), y=-228, z=40)
    parts.append(s3d.material(grate, *STEEL))

    for sx, tag, col in ((-1, "l", RED), (1, "r", BLUE)):
        # glass tank with a real hollowed cavity
        bowl = s3d.at(s3d.box("chill_bowl_glass", 200, 300, 440), x=sx * 110, y=20, z=280)
        cavity = s3d.at(s3d.box("bowl_cavity_cut", 176, 276, 415), x=sx * 110, y=20, z=285)
        bowl = s3d.cut(bowl, cavity)
        parts.append(s3d.material(bowl, *GLASS, opacity=0.35))
        # slush fill touching the glass walls
        slush = s3d.at(s3d.box(f"slush_fill_{tag}", 184, 284, 330), x=sx * 110, y=20, z=300)
        parts.append(s3d.material(slush, *col))
        # auger spindle rising from the slush into the top cap
        with s3d.facets(10):
            auger = s3d.at(s3d.cylinder(f"auger_spindle_{tag}", 60, 430), x=sx * 110, y=20, z=296)
            parts.append(s3d.material(auger, *WHITE))
        # insulated top cap
        cap = s3d.at(s3d.box(f"top_cap_{tag}", 210, 310, 60), x=sx * 110, y=20, z=720)
        parts.append(s3d.material(cap, *BLACK))
        # pour lever pivot on the bowl front + pull handle leaf
        pivot = s3d.at(s3d.box(f"tap_pivot_{tag}", 60, 40, 60), x=sx * 110, y=-140, z=300)
        parts.append(s3d.material(pivot, *BLACK))
        handle = s3d.at(s3d.box(f"tap_handle_{tag}", 46, 26, 150), x=sx * 110, y=-152, z=170)
        handle = s3d.material(handle, *STEEL)
        leaf = s3d.group(f"tap_leaf_{tag}", handle)
        s3d.joint(f"tap_lever_{tag}", leaf, on=s3d.bbox(pivot, "-Y+Z"),
                  kind="revolute", axis="X", range=(0, 45))
        parts.append(leaf)

    return s3d.assembly("bodega_slushie_twin_tank", *parts)
