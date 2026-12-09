"""Trio of crimson and rose-gold heart foil balloons on a velvet tassel anchor."""
import sand3d as s3d

VELVET = ("velvet", "#B82525")
CRIMSON = ("painted_metal", "#DC2626")
ROSE = ("painted_metal", "#F472B6")
GOLD = ("painted_metal", "#D4A843")

WIDTH = 480
DEPTH = 240
HEIGHT = 1380


def build():
    parts = []
    with s3d.facets(8):
        # Weighted velvet tassel anchor seated at z=0
        anchor = s3d.at(
            s3d.material(s3d.cylinder("velvet_tassel_anchor", 120, 110), *VELVET),
            x=0,
            y=0,
            z=0,
        )
        parts.append(anchor)

        # Three plump heart foil balloons (240x240x240 each)
        heart_specs = [
            ("crimson_heart", CRIMSON, -120, 0, 1140, 0),
            ("rose_heart", ROSE, 120, 0, 1140, 0),
            ("gold_heart", GOLD, 0, 0, 1020, 180),
        ]
        for name, mat, hx, hy, hz, rz in heart_specs:
            heart = s3d.at(
                s3d.material(s3d.box(name, 240, 240, 240), *mat),
                x=hx,
                y=hy,
                z=hz,
                rz=rz,
            )
            parts.append(heart)

    return s3d.assembly("val_balloon_cluster_heart_foil", *parts)
