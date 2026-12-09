"""Ultra-thin flat paddle aluminium pod vape seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#B8C0C8")
POD = ("plastic", "#1E2024")
LIGHT = ("light", "#48E8FF")


def build():
    parts = []
    with s3d.facets(8):
        # Ultra-thin flat paddle aluminium body (36 x 14 x 92 at z=0)
        body = s3d.at(
            s3d.material(s3d.box("paddle_body", 36, 14, 92), *ALU),
            z=0,
        )
        parts.append(body)

        # Top pod (36 x 14 x 20 at z=92)
        pod = s3d.at(
            s3d.material(s3d.box("top_pod", 36, 14, 20), *POD),
            z=92,
        )
        parts.append(pod)

        # Glowing cyan charge bar on front face (y=-7)
        bar = s3d.at(
            s3d.material(s3d.box("charge_bar", 10, 2, 24), *LIGHT),
            y=-6,
            z=34,
        )
        parts.append(bar)

    return s3d.assembly("vape_pen_flat_paddle", *parts)
