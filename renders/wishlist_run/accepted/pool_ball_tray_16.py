"""Molded `plastic` (#24282e) 16-ball billiard storage tray seated at z=0 holding a full set of colorful `glossy_plastic` (#2e58a8) pool balls."""
import sand3d as s3d

TRAY = ("plastic", "#24282E")
BALL_COLORS = [
    ("glossy_plastic", "#F4C400"),
    ("glossy_plastic", "#1E58A8"),
    ("glossy_plastic", "#D42626"),
    ("glossy_plastic", "#7A38A8"),
    ("glossy_plastic", "#F26B1D"),
    ("glossy_plastic", "#1F7A42"),
    ("glossy_plastic", "#8B2222"),
    ("glossy_plastic", "#222222"),
]


def build():
    parts = []
    with s3d.facets(12):
        tray = s3d.at(s3d.material(s3d.cylinder("tray_base", 260, 14), *TRAY), z=0)
        parts.append(tray)
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ball_{i}", 52, 34), *BALL_COLORS[i]), x=-78 + i * 52, y=-45, z=14))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ball_b_{i}", 52, 34), *BALL_COLORS[i]), x=-78 + i * 52, y=45, z=14))
    return s3d.assembly("pool_ball_tray_16", *parts)
