"""Jack-o'-lantern trick-or-treat pail overflowing with candy corn."""
import sand3d as s3d

ORANGE = ("plastic", "#f97316")
BLACK = ("plastic", "#1e2226")
YELLOW = ("plastic", "#facc15")
WHITE = ("plastic", "#f8fafc")
GOLD = ("plastic", "#f59e0b")

WIDTH = 210
DEPTH = 210
HEIGHT = 230


def build():
    parts = []
    with s3d.facets(8):
        # Faceted pumpkin bucket (d=170, h=150) seated at z=0
        bucket_outer = s3d.at(
            s3d.material(s3d.cone("pumpkin_bucket", 130, 150, d2=170), *ORANGE),
            z=0,
        )
        bucket_cav = s3d.at(
            s3d.cylinder("pumpkin_bucket_cavity", 146, 140),
            z=14,
        )
        bucket = s3d.cut(bucket_outer, bucket_cav)
        parts.append(bucket)

        # Carved black jack-o'-lantern face on -Y front
        for ex in (-32, 32):
            eye = s3d.at(
                s3d.material(s3d.box(f"pumpkin_eye_{ex}", 22, 16, 22), *BLACK),
                x=ex,
                y=-72,
                z=92,
            )
            parts.append(eye)
        mouth = s3d.at(
            s3d.material(s3d.box("pumpkin_grin", 64, 16, 16), *BLACK),
            x=0,
            y=-74,
            z=52,
        )
        parts.append(mouth)

        # Arched black bail handle spanning 210 mm wide, reaching z=230
        for sx in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"handle_post_{sx}", 14, 14, 80), *BLACK),
                x=sx * 98,
                y=0,
                z=150,
            )
            parts.append(post)
        handle_top = s3d.at(
            s3d.material(s3d.box("handle_top", 210, 14, 14), *BLACK),
            x=0,
            y=0,
            z=216,
        )
        parts.append(handle_top)

        # Overflowing tri-color candy corn cones (>=10 mm thick)
        with s3d.facets(6):
            for i, (cx, cy, cz, mat) in enumerate([
                (-28, -18, 142, YELLOW),
                (26, -20, 146, WHITE),
                (0, 24, 144, GOLD),
                (-22, 22, 156, WHITE),
                (24, 18, 158, YELLOW),
                (0, -24, 154, GOLD),
                (-10, 0, 168, YELLOW),
                (14, -8, 166, WHITE),
            ]):
                corn = s3d.at(
                    s3d.material(s3d.cone(f"candy_corn_{i}", 22, 34, d2=10), *mat),
                    x=cx,
                    y=cy,
                    z=cz,
                )
                parts.append(corn)

    return s3d.assembly("hallow_candy_corn_bucket", *parts)
