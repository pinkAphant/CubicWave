"""kit_toaster_4slice — retro mint 4-slice family toaster, dual carriage levers."""
import sand3d as s3d

MINT = ("painted_metal", "#88C5BC")
CHROME = ("chrome", "#DCE0E6")
BLACK = ("glossy_plastic", "#26292E")
RUBBER = ("rubber", "#242629")


def build():
    parts = []
    with s3d.facets(8):
        for x in (-125, 125):
            for y in (-105, 105):
                parts.append(s3d.at(s3d.material(s3d.cylinder("rubber_foot", 26, 30), *RUBBER),
                                    x=x, y=y, z=0))
        body = s3d.box("toaster_body", 320, 290, 160)
        body = s3d.chamfer(body, 12, edges="all")
        body = s3d.at(s3d.material(body, *MINT), z=30)
        parts.append(body)
        top = s3d.box("chrome_top", 300, 250, 14)
        top = s3d.at(s3d.material(top, *CHROME), z=190)
        for i, (x, y) in enumerate(((-76, -62), (76, -62), (-76, 62), (76, 62))):
            slot = s3d.at(s3d.box(f"slot_cut_{i}", 130, 30, 80), x=x, y=y, z=170)
            top = s3d.cut(top, slot)
        parts.append(top)
        for i, x in enumerate((-110, 110)):
            dial = s3d.cylinder(f"browning_dial_{i}", 44, 12)
            dial = s3d.material(dial, *BLACK)
            dial = s3d.at(dial, x=x, y=-135, z=100, rx=90)
            parts.append(dial)
        for i, x in enumerate((-60, 60)):
            knob = s3d.box(f"carriage_knob_{i}", 18, 8, 56)
            knob = s3d.at(s3d.material(knob, *BLACK), x=x, y=-139, z=130)
            parts.append(knob)
            s3d.joint(f"lever_{'left' if i == 0 else 'right'}_slide", knob,
                      on=s3d.bbox(body, "-Y+Z"), kind="prismatic", axis="Z", range=(-70, 0))
    return s3d.assembly("kit_toaster_4slice", *parts)
