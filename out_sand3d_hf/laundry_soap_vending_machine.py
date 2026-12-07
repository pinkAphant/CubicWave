"""Wall-mounted 4-column laundromat detergent box vending dispenser."""
import sand3d as s3d

CREAM = ("painted_metal", "#E6E0D0")
CHROME = ("chrome", "#D0D6DC")
GLASS = ("glass", "#C8DDE6")
DET_COLORS = ["#E05A47", "#3B82C4", "#E5B83B", "#3DA35D"]


def build():
    # Hollowed cream steel housing (560 x 240 x 880)
    outer = s3d.at(
        s3d.material(s3d.box("vending_cabinet", 560, 240, 880), *CREAM),
        y=10,
        z=0,
    )
    cavity = s3d.at(
        s3d.box("vending_cavity", 480, 180, 760),
        y=-30,
        z=60,
    )
    cabinet = s3d.cut(outer, cavity)

    parts = [cabinet]

    # 4 vertical detergent-box columns inside resting against rear wall
    for i, hex_c in enumerate(DET_COLORS):
        cx = -174 + i * 116
        col = s3d.at(
            s3d.material(s3d.box(f"detergent_col_{i}", 90, 90, 560), "plastic", hex_c),
            x=cx,
            y=25,
            z=180,
        )
        parts.append(col)

    # Hinged front reload service door with glass preview strip, 4 pull knobs, and coin slots
    door_panel = s3d.at(
        s3d.material(s3d.box("reload_door_panel", 500, 16, 660), *CREAM),
        y=-108,
        z=190,
    )
    preview_glass = s3d.at(
        s3d.material(s3d.box("preview_glass_strip", 440, 8, 130), *GLASS),
        y=-118,
        z=620,
    )
    door_parts = [door_panel, preview_glass]
    for i in range(4):
        cx = -174 + i * 116
        knob = s3d.at(
            s3d.material(s3d.box(f"pull_knob_{i}", 34, 18, 28), *CHROME),
            x=cx,
            y=-121,
            z=420,
        )
        slot = s3d.at(
            s3d.material(s3d.box(f"coin_slot_{i}", 24, 14, 42), *CHROME),
            x=cx,
            y=-119,
            z=490,
        )
        door_parts.extend([knob, slot])

    door_group = s3d.group("soap_door_group", *door_parts)
    hinge = s3d.joint(
        "soap_reload_door",
        door_group,
        on=s3d.bbox(cabinet, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )

    return s3d.assembly("laundry_soap_vending_machine", *parts, hinge)
