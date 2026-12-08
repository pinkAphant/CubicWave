"""Five-heart foil balloon bouquet on a brass star weight."""
import sand3d as s3d

WIDTH = 720
DEPTH = 520
HEIGHT = 1850
BRASS = ("brass", "#D4A23E")
LINEN = ("fabric", "#E8E4DC")
CRIMSON = ("glossy_plastic", "#D81E42")
PINK = ("glossy_plastic", "#F488AC")


def heart_profile():
    return s3d.poly([
        (0, -110), (-90, -20), (-110, 45), (-95, 95),
        (-55, 110), (-20, 90), (0, 55), (20, 90),
        (55, 110), (95, 95), (110, 45), (90, -20),
    ])


def build():
    with s3d.facets(8):
        star_points = []
        for i in range(10):
            import math
            radius = 105 if i % 2 == 0 else 55
            angle = math.radians(90 + i * 36)
            star_points.append((round(radius * math.cos(angle)), round(radius * math.sin(angle))))
        star = s3d.at(s3d.extrude("brass_wrapped_star_weight", s3d.poly(star_points), 45), z=0)
        parts = [s3d.material(star, *BRASS)]
        for i, x in enumerate((-240, -120, 0, 120, 240)):
            ribbon = s3d.at(s3d.extrude(f"taut_fabric_ribbon_{i}", s3d.rect(12, 12), 1250), x=x, z=45)
            parts.append(s3d.material(ribbon, *LINEN))
    with s3d.facets(10):
        for i, (x, y, z, size, mat) in enumerate((
            (-220, 0, 1320, 1.0, CRIMSON), (220, 0, 1320, 1.0, PINK),
            (-110, 20, 1510, 1.0, PINK), (110, 20, 1510, 1.0, CRIMSON),
            (0, 0, 1690, 1.0, CRIMSON),
        )):
            heart = s3d.at(s3d.extrude(f"faceted_foil_heart_{i}", heart_profile(), 120),
                           x=x, y=y + 60, z=z, rx=90, scale=size)
            parts.append(s3d.material(heart, *mat))
    return s3d.assembly("sd_balloon_bouquet_foil_heart_cluster", *parts)
