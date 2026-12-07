"""Chunky low-poly black plastic TV remote control lying flat at z=0."""
import sand3d as s3d

BODY = ("plastic", "#23262A")
RED = ("rubber", "#D63A32")
DPAD = ("rubber", "#3E424A")
BUTTON = ("plastic", "#525760")
IR_GLASS = ("glass", "#1A1E24")


def build():
    # Main body (54 x 198 x 16) at y=6 -> spans y=-93..+105
    body = s3d.at(
        s3d.material(s3d.box("remote_body", 54, 198, 16), *BODY),
        y=6,
        z=0,
    )

    # Dark glass front IR emitter nose (spans y=-105..-93 -> 210 mm total)
    ir_nose = s3d.at(
        s3d.material(s3d.box("ir_emitter_nose", 36, 12, 12), *IR_GLASS),
        y=-99,
        z=2,
    )

    # Red rubber power button
    power_btn = s3d.at(
        s3d.material(s3d.box("power_button", 12, 12, 10), *RED),
        x=-14,
        y=-76,
        z=14,
    )

    # Raised circular rubber D-pad ring (top at z=24)
    with s3d.facets(10):
        dpad = s3d.at(
            s3d.material(s3d.cylinder("dpad_ring", 28, 10), *DPAD),
            y=-40,
            z=14,
        )

    # Channel / volume rocker bars
    vol_rocker = s3d.at(
        s3d.material(s3d.box("volume_rocker", 12, 34, 10), *BUTTON),
        x=-14,
        y=4,
        z=14,
    )
    ch_rocker = s3d.at(
        s3d.material(s3d.box("channel_rocker", 12, 34, 10), *BUTTON),
        x=14,
        y=4,
        z=14,
    )

    # Number-pad button rows
    num_rows = []
    for i, ny in enumerate((38, 56, 74, 90)):
        row = s3d.at(
            s3d.material(s3d.box(f"numpad_row_{i}", 38, 10, 10), *BUTTON),
            y=ny,
            z=13,
        )
        num_rows.append(row)

    return s3d.assembly(
        "tech_tv_remote",
        body,
        ir_nose,
        power_btn,
        dpad,
        vol_rocker,
        ch_rocker,
        *num_rows,
    )
