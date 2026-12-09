"""Pair of slotted cylindrical disc-toss goals with flying disc (1250x520x520 mm)."""
import sand3d as s3d

DARK = ("plastic", "#1E2228")
ORANGE = ("plastic", "#E86A28")
TEAL = ("plastic", "#28B8A8")


def build():
    parts = []
    with s3d.facets(12):
        for i, cx in enumerate((-400, 400)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"goal_{i}", 520, 420), *DARK), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"disc_{i}", 260, 24), *(ORANGE if i == 0 else TEAL)), x=cx, z=420))
    return s3d.assembly("ev_tailgate_games_kanjam_goal_cylinder", *parts)
