"""Turkish swan-neck mosaic glass table lamp with brass filigree base."""
import sand3d as s3d

BRASS = ("brass", "#C9983E")
RUBY = ("glass", "#E0287A")
TURQ = ("glass", "#28B8C9")
AMBER = ("glass", "#F2A838")


def build():
    parts = []
    with s3d.facets(12):
        # Stepped brass filigree base seated at z=0
        base_1 = s3d.at(s3d.material(s3d.cylinder("lamp_base_foot", 280, 24), *BRASS), z=0)
        base_2 = s3d.at(s3d.material(s3d.cylinder("lamp_base_crown", 180, 36), *BRASS), z=24)
        parts.extend([base_1, base_2])

        # Curved swan-neck brass stem rising to z=680
        stem = s3d.material(s3d.wire("swan_neck_stem", [
            (0, 0, 60),
            (0, 0, 260),
            (0, 0, 420),
            (0, 0, 540),
            (0, 0, 620),
            (0, 0, 680),
        ], 24), *BRASS)
        parts.append(stem)

        # Suspended ruby-and-turquoise mosaic glass globe (d=220, z=180..400)
        with s3d.facets(8):
            globe = s3d.at(s3d.material(s3d.sphere("mosaic_glass_globe", 220), *RUBY), z=180)
            parts.append(globe)

            # Turquoise and amber mosaic glass facets around the globe
            for i, (mx, my) in enumerate([(-75, 0), (75, 0), (0, -75), (0, 75)]):
                facet = s3d.at(
                    s3d.material(s3d.box(f"mosaic_facet_{i}", 48, 48, 48), *(TURQ if i % 2 == 0 else AMBER)),
                    x=mx,
                    y=my,
                    z=266,
                )
                parts.append(facet)

    return s3d.assembly("wf_carnival_turkish_mosaic_lamp", *parts)
