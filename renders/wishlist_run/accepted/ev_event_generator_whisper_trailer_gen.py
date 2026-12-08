"""Sound-attenuated towable event generator on dual wheels with louvered vents."""
import sand3d as s3d

CREAM = ("painted_metal", "#E8E4DA")
DARK = ("painted_metal", "#2A2E34")
RUBBER = ("rubber", "#1C1E22")
STEEL = ("steel", "#3A4048")
BRASS = ("brass", "#C89B42")

W, D, H = 2400, 1350, 1780


def build():
    parts = []
    # Dual rubber wheels at z=0 (d=420, rx=90 centers at z=210)
    with s3d.facets(12):
        for side, wx in [("left", -1020), ("right", 1020)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_{side}", 420, 140), *RUBBER),
                x=wx,
                y=0,
                z=210,
                rx=90,
            )
            parts.append(wheel)

    # Tow tongue frame at -Y (y=-675..-320)
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 120, 355, 80), *STEEL), x=0, y=-497, z=180)
    coupler = s3d.at(s3d.material(s3d.box("tow_coupler", 160, 160, 120), *DARK), x=0, y=-595, z=160)
    parts.extend([tongue, coupler])

    # Main generator housing (2040 x 1020 x 1220 at z=220..1440)
    housing = s3d.at(s3d.material(s3d.box("gen_housing", 2040, 1020, 1220), *CREAM), x=0, y=0, z=220)
    parts.append(housing)

    # Louvered vent slats on -Y face
    for i in range(5):
        slat = s3d.at(
            s3d.material(s3d.box(f"vent_slat_{i}", 680, 24, 44), *DARK),
            x=-560,
            y=-516,
            z=420 + i * 110,
        )
        parts.append(slat)

    # Camlock service panel on +Y face
    panel = s3d.at(s3d.material(s3d.box("camlock_panel", 560, 24, 680), *DARK), x=520, y=516, z=480)
    with s3d.facets(8):
        camlock = s3d.at(
            s3d.material(s3d.cylinder("camlock_latch", 64, 32), *BRASS),
            x=740,
            y=528,
            z=820,
            rx=90,
        )
    parts.extend([panel, camlock])

    # Top exhaust muffler + outlet stack (z=1440..1780)
    with s3d.facets(12):
        muffler = s3d.at(
            s3d.material(s3d.cylinder("exhaust_muffler", 220, 220), *DARK),
            x=-620,
            y=120,
            z=1440,
        )
        stack = s3d.at(
            s3d.material(s3d.cylinder("exhaust_stack", 120, 120), *STEEL),
            x=-620,
            y=120,
            z=1660,
        )
    parts.extend([muffler, stack])

    return s3d.assembly("ev_event_generator_whisper_trailer_gen", *parts)
