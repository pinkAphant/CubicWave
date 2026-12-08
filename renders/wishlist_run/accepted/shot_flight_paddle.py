"""Handled oak wooden shot-flight paddle seated at z=0 with four recessed holes holding glass shot glasses."""
import sand3d as s3d

OAK = ("oak", "#946A42")
GLASS = ("glass", "#D8EEF4")


def build():
    parts = []
    # Paddle handle seated at z=0
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paddle_handle", 24, 140), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("paddle_grip", 32, 48), *OAK), z=120))

    # Paddle blade with 4 recessed shot holes
    blade = s3d.at(s3d.material(s3d.box("paddle_blade", 220, 160, 24), *OAK), z=140)
    with s3d.facets(8):
        for i, (hx, hy) in enumerate(((-60, -36), (60, -36), (-60, 36), (60, 36))):
            blade = s3d.hole(blade, 44, depth=16, on=(hx, hy))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shot_glass_{i}", 38, 48), *GLASS), x=hx, y=hy, z=148))
    parts.append(blade)

    return s3d.assembly("shot_flight_paddle", *parts)
