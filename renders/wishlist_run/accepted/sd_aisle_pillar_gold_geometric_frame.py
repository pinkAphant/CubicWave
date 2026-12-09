"""Open 4-post brass geometric frame overflowing with red roses and greenery."""
import sand3d as s3d

BRASS = ("brass", "#D4A23E")
ROSE = ("fabric", "#C8223A")
LEAF = ("leaf", "#3E6830")
FOAM = ("foam", "#2A3228")


def build():
    parts = []
    # Open rectangular 4-post brass frame (340 x 340 x 960)
    for name, px, py in [
        ("post_fl", -150, -150),
        ("post_fr", 150, -150),
        ("post_bl", -150, 150),
        ("post_br", 150, 150),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 40, 40, 960), *BRASS), x=px, y=py, z=0))

    # Upper and lower brass cross rails
    for rz in (220, 920):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_f_{rz}", 300, 24, 24), *BRASS), y=-150, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_b_{rz}", 300, 24, 24), *BRASS), y=150, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_l_{rz}", 24, 300, 24), *BRASS), x=-150, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_r_{rz}", 24, 300, 24), *BRASS), x=150, z=rz))

    # Upper floral foam tray at z=920..960
    parts.append(s3d.at(s3d.material(s3d.box("floral_foam_tray", 260, 260, 40), *FOAM), z=920))

    # Overflowing red roses and greenery
    with s3d.facets(6):
        for i, (rx, ry) in enumerate([(-70, -70), (0, -80), (70, -60), (-80, 0), (0, 0), (80, 10), (-60, 70), (10, 75), (70, 65)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"rose_{i}", 64), *ROSE), x=rx, y=ry, z=900))
        for i, (lx, ly) in enumerate([(-110, -40), (110, -30), (-40, -110), (50, 110), (-90, 90), (90, -90)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"greenery_{i}", 48, 48, 24), *LEAF), x=lx, y=ly, z=936))

    return s3d.assembly("sd_aisle_pillar_gold_geometric_frame", *parts)
