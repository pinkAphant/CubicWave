"""kit_toaster_2slice — 1950s chrome 2-slice toaster with cut slots and side lever."""
import sand3d as s3d

CHROME = ("chrome", "#D7DCE2")
BLACK = ("glossy_plastic", "#26292E")
RUBBER = ("rubber", "#242629")


def build():
    parts = []
    with s3d.facets(8):
        for x in (-90, 90):
            for y in (-62, 62):
                parts.append(s3d.at(s3d.material(s3d.cylinder("rubber_foot", 26, 30), *RUBBER),
                                    x=x, y=y, z=0))
        shell = s3d.box("toaster_shell", 240, 176, 170)
        shell = s3d.chamfer(shell, 12, edges="all")
        shell = s3d.at(s3d.material(shell, *CHROME), z=30)
        for i, x in enumerate((-40, 40)):
            slot = s3d.at(s3d.box(f"slot_cut_{i}", 32, 140, 110), x=x, y=0, z=110)
            shell = s3d.cut(shell, slot)
        parts.append(shell)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"end_cheek_{sx}", 16, 150, 120), *BLACK),
                                x=sx * 128, z=60))
        dial = s3d.cylinder("browning_dial", 40, 10)
        dial = s3d.material(dial, *BLACK)
        dial = s3d.at(dial, x=131, z=100, ry=90)
        parts.append(dial)
        knob = s3d.box("carriage_lever", 10, 30, 56)
        knob = s3d.at(s3d.material(knob, *BLACK), x=-137, z=120)
        parts.append(knob)
        s3d.joint("lever_slide", knob, on=s3d.bbox(shell, "-X+Z"), kind="prismatic",
                  axis="Z", range=(-70, 0))
    return s3d.assembly("kit_toaster_2slice", *parts)
