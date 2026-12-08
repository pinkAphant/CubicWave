"""Cute wind-up waddling penguin with orange beak, feet, and side wind key."""
import sand3d as s3d

BLACK = ("plastic", "#262930")
WHITE = ("plastic", "#F2F4F6")
ORANGE = ("plastic", "#F07A24")
CHROME = ("chrome", "#D4DAE0")


def build():
    parts = []
    with s3d.facets(8):
        # Orange feet seated flush at z=0
        foot_l = s3d.at(s3d.material(s3d.box("penguin_foot_l", 18, 26, 10), *ORANGE), x=-14, y=-8, z=0)
        foot_r = s3d.at(s3d.material(s3d.box("penguin_foot_r", 18, 26, 10), *ORANGE), x=14, y=-8, z=0)
        # Plump black egg-shaped body
        body = s3d.at(s3d.material(s3d.sphere("penguin_body", 56), *BLACK), z=8)
        # White belly patch
        belly = s3d.at(s3d.material(s3d.sphere("penguin_belly", 42), *WHITE), y=-12, z=14)
        # Orange beak
        beak = s3d.at(s3d.material(s3d.cone("penguin_beak", 14, 14, d2=2), *ORANGE), y=-24, z=48, rx=90)
        # Side chrome wind key
        key_shaft = s3d.at(s3d.material(s3d.cylinder("wind_key_shaft", 8, 16), *CHROME), x=22, z=42, ry=90)
        key_loop = s3d.at(s3d.material(s3d.torus("wind_key_loop", 20, 6), *CHROME), x=38, z=42, ry=90)
        parts.extend([foot_l, foot_r, body, belly, beak, key_shaft, key_loop])

    return s3d.assembly("windup_penguin_waddle", *parts)
