"""Matched pair of retail storefront EAS anti-theft security pedestal gates."""
import sand3d as s3d

SHOE = ("painted_metal", "#2A2D32")
ALU = ("aluminium", "#C4CCD2")
GLASS = ("glass", "#DDEEF2")
ALARM = ("light", "#FF2A2A")


def build():
    # Flush floor threshold cable conduit connecting both towers cleanly (raised 4 mm from z=0)
    threshold = s3d.at(
        s3d.material(s3d.box("floor_threshold_conduit", 1200, 80, 10), *SHOE),
        z=4,
    )
    parts = [threshold]

    # Two towers spaced 1120 mm clear walkway between them (x=±655, width 190 -> 1500 mm overall)
    for sx in (-1, 1):
        tx = sx * 655
        shoe = s3d.at(
            s3d.material(s3d.box(f"base_shoe_{sx}", 190, 140, 80), *SHOE),
            x=tx,
            z=0,
        )
        post_in = s3d.at(
            s3d.material(s3d.box(f"post_inner_{sx}", 28, 60, 1400), *ALU),
            x=tx - sx * 81,
            z=80,
        )
        post_out = s3d.at(
            s3d.material(s3d.box(f"post_outer_{sx}", 28, 60, 1400), *ALU),
            x=tx + sx * 81,
            z=80,
        )
        arch_top = s3d.at(
            s3d.material(s3d.box(f"arch_top_{sx}", 190, 60, 40), *ALU),
            x=tx,
            z=1480,
        )
        infill = s3d.at(
            s3d.material(s3d.box(f"glass_infill_{sx}", 134, 12, 1380), *GLASS),
            x=tx,
            z=80,
        )
        alarm = s3d.at(
            s3d.material(s3d.box(f"alarm_lens_{sx}", 44, 44, 20), *ALARM),
            x=tx,
            z=1520,
        )
        parts.extend([shoe, post_in, post_out, arch_top, infill, alarm])

    return s3d.assembly("bodega_eas_security_gate", *parts)
