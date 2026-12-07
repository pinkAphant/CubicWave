"""Modern faceted gold star award trophy."""
import math
import sand3d as s3d

MARBLE = ("marble", "#25282D")
BRASS = ("brass", "#DFB24C")
CHROME = ("chrome", "#D8DCE0")


def _star_points(n_pts, r_outer, r_inner):
    pts = []
    for i in range(n_pts * 2):
        angle = math.radians(90 + i * (180 / n_pts))
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((round(r * math.cos(angle)), round(r * math.sin(angle))))
    return pts


def build():
    plinth = s3d.at(
        s3d.material(s3d.box("marble_plinth", 120, 110, 90), *MARBLE),
        y=5,
        z=0,
    )
    plaque = s3d.at(
        s3d.material(s3d.box("brass_plaque", 84, 10, 36), *BRASS),
        y=-55,
        z=27,
    )

    with s3d.facets(12):
        collar = s3d.at(
            s3d.material(s3d.cone("chrome_collar", 58, 86, d2=34), *CHROME),
            z=90,
        )

    # Chunky 28 mm thick extruded 5-pointed brass star rising upright to z=260 (<=120 mm wide)
    pts = _star_points(5, 62, 28)
    star_raw = s3d.material(s3d.extrude("brass_star", s3d.poly(pts), 28), *BRASS)
    star = s3d.at(star_raw, rx=90, y=14, z=198)

    return s3d.assembly("decor_trophy_star_award", plinth, plaque, collar, star)
