"""Wind-up swimming bath turtle with domed hex shell and brass key."""
import sand3d as s3d

GREEN = ("plastic", "#42A858")
LIME = ("plastic", "#98D46A")
BRASS = ("brass", "#D8A84E")

WIDTH = 104
DEPTH = 118
HEIGHT = 56


def build():
    parts = []
    with s3d.facets(12):
        # Four flipper paddles seated flush at z=0
        for sx in (-1, 1):
            for sy in (-1, 1):
                flipper = s3d.at(
                    s3d.material(s3d.box(f"flipper_paddle_{sx}_{sy}", 28, 24, 10), *LIME),
                    x=sx * 38,
                    y=sy * 28,
                    z=0,
                )
                parts.append(flipper)

        # Flat-bottomed hexagonal shell body (z=6..36)
        shell_body = s3d.at(
            s3d.material(s3d.extrude("turtle_shell_body", s3d.polygon(6, 88), 30), *GREEN),
            y=6,
            z=6,
        )
        # Domed hex shell top (z=36..56)
        shell_dome = s3d.at(
            s3d.material(s3d.extrude("turtle_shell_dome", s3d.polygon(6, 76), 20), *GREEN),
            y=6,
            z=36,
        )
        # Protruding head at front (-Y)
        head = s3d.at(
            s3d.material(s3d.box("turtle_head", 28, 28, 22), *LIME),
            y=-45,
            z=14,
        )
        # Bottom brass wind-key (z=0..14)
        wind_key = s3d.at(
            s3d.material(s3d.box("brass_wind_key", 14, 14, 14), *BRASS),
            y=10,
            z=0,
        )

    parts.extend([shell_body, shell_dome, head, wind_key])
    return s3d.assembly("bath_turtle_windup", *parts)
