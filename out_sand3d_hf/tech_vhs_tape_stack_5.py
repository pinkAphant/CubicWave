"""Flat living-room stack of 5 retro VHS video cassettes in slipcases."""
import sand3d as s3d

LABEL = ("plastic", "#F2EFE6")
SPINE_EDGE = ("plastic", "#1C1E22")
TAPES = [
    ("vhs_cobalt", ("plastic", "#2A5DA8"), 0),
    ("vhs_crimson", ("plastic", "#C9342C"), 4),
    ("vhs_mustard", ("plastic", "#D9A834"), -3),
    ("vhs_teal", ("plastic", "#2A8C82"), 3),
    ("vhs_black", ("plastic", "#282C32"), -4),
]


def build():
    parts = []
    for i, (name, mat, yaw) in enumerate(TAPES):
        z_pos = i * 29
        sleeve = s3d.at(
            s3d.material(s3d.box(name, 192, 108, 29), *mat),
            z=z_pos,
            rz=yaw,
        )
        # Exposed black cassette spine + white label bar on -Y front
        label = s3d.at(
            s3d.material(s3d.box(f"{name}_label", 136, 10, 15), *LABEL),
            y=-52,
            z=z_pos + 7,
            rz=yaw,
        )
        parts.extend([sleeve, label])

    return s3d.assembly("tech_vhs_tape_stack_5", *parts)
