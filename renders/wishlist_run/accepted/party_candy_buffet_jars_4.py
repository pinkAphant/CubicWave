"""Four apothecary glass candy-bar jars with scoops seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
CHROME = ("chrome", "#dce2e8")
CANDY_COLORS = [
    ("plastic", "#ec4899"),
    ("plastic", "#38bdf8"),
    ("plastic", "#facc15"),
    ("plastic", "#4ade80"),
]

WIDTH = 560
DEPTH = 180
HEIGHT = 280


def build():
    parts = []
    with s3d.facets(8):
        for i in range(4):
            cx = -210 + i * 140
            jar_h = 160 + (i % 2) * 24
            # Footed glass jar (hollowed via shell)
            jar_outer = s3d.at(
                s3d.material(s3d.cylinder(f"candy_jar_{i}", 116, jar_h), *GLASS),
                x=cx,
                y=0,
                z=0,
            )
            jar = s3d.shell(jar_outer, 10, open="+Z")
            parts.append(jar)

            # Colorful gumball fill inside jar
            fill = s3d.at(
                s3d.material(s3d.cylinder(f"gumball_fill_{i}", 94, jar_h - 24), *CANDY_COLORS[i]),
                x=cx,
                y=0,
                z=10,
            )
            parts.append(fill)

            # Chrome scoop resting on rim
            scoop_cup = s3d.at(
                s3d.material(s3d.cylinder(f"scoop_cup_{i}", 44, 24), *CHROME),
                x=cx + 24,
                y=-18,
                z=jar_h - 12,
            )
            scoop_handle = s3d.at(
                s3d.material(s3d.box(f"scoop_handle_{i}", 16, 72, 10), *CHROME),
                x=cx + 24,
                y=24,
                z=jar_h - 4,
            )
            parts.extend([scoop_cup, scoop_handle])

    return s3d.assembly("party_candy_buffet_jars_4", *parts)
