"""Yellow survey Geiger counter with pancake wand probe."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D6A822")
STEEL = ("steel", "#383C40")
DIAL_GLASS = ("glass", "#D8E4DC")
PROBE_BLK = ("plastic", "#24262A")


def build():
    parts = []
    # Meter box (240 x 140 x 110) at z=0..110
    box = s3d.at(s3d.material(s3d.box("meter_box", 240, 140, 110), *YELLOW), z=0)
    parts.append(box)

    # Top steel carry handle (z=110..165)
    with s3d.facets(8):
        h_l = s3d.at(s3d.material(s3d.cylinder("handle_l", 16, 55), *STEEL), x=-75, y=0, z=110)
        h_r = s3d.at(s3d.material(s3d.cylinder("handle_r", 16, 55), *STEEL), x=75, y=0, z=110)
        h_bar = s3d.at(s3d.material(s3d.cylinder("handle_bar", 16, 166), *STEEL), x=-83, y=0, z=157, ry=90)
        parts.extend([h_l, h_r, h_bar])

    # Recessed glass needle dial on front (-Y)
    dial = s3d.at(s3d.material(s3d.box("needle_dial", 110, 12, 68), *DIAL_GLASS), x=0, y=-72, z=22)
    parts.append(dial)

    # Side-clipped circular pancake probe on +X (d=140 -> total X=240)
    with s3d.facets(12):
        probe = s3d.at(
            s3d.material(s3d.cylinder("pancake_probe", 140, 24), *PROBE_BLK),
            x=100, y=0, z=55, ry=90,
        )
        parts.append(probe)

    return s3d.assembly("geiger_pancake_probe", *parts)
