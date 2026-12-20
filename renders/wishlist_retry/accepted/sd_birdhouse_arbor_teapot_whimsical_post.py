"""Whimsical ceramic-teapot birdhouse on a sage post."""
import sand3d as s3d

PINE = ("pine", "#B8D898")
CERAMIC = ("ceramic", "#F4A8C8")
DOT = ("ceramic", "#FFFFFF")
HOLE = ("walnut", "#3E2723")


def build():
    parts = []
    # Base plinth seated at z=0
    with s3d.facets(8):
        plinth = s3d.at(s3d.material(s3d.cylinder("post_plinth", 220, 60), *PINE), z=0)
        post = s3d.at(s3d.material(s3d.cylinder("sage_post", 90, 1060), *PINE), z=60)
        parts.extend([plinth, post])

    # Ceramic teapot body (hollowed cavity)
    with s3d.facets(10):
        body_outer = s3d.at(s3d.material(s3d.sphere("teapot_body", 320), *CERAMIC), z=1120)
        body_cut = s3d.at(s3d.sphere("teapot_cavity", 260), z=1160)
        body = s3d.cut(body_outer, body_cut)
        parts.append(body)

    # Curved spout + entry hole
    with s3d.facets(8):
        spout = s3d.at(s3d.material(s3d.cone("teapot_spout", 90, 220, d2=48), *CERAMIC), x=150, z=1220, ry=55)
        entry = s3d.at(s3d.material(s3d.cylinder("entry_hole", 80, 40), *HOLE), x=-140, z=1260, ry=90)
        parts.extend([spout, entry])

    # Polka dots
    with s3d.facets(6):
        for i, (dx, dy, dz) in enumerate([
            (-110, -110, 1220),
            (110, -110, 1220),
            (-110, 110, 1220),
            (110, 110, 1220),
        ]):
            dot = s3d.at(s3d.material(s3d.sphere(f"polka_dot_{i}", 48), *DOT), x=dx, y=dy, z=dz)
            parts.append(dot)

    # Lid + finial knob reaching z=1520
    with s3d.facets(10):
        lid = s3d.at(s3d.material(s3d.cone("teapot_lid", 220, 80, d2=120), *CERAMIC), z=1400)
        knob = s3d.at(s3d.material(s3d.sphere("finial_knob", 60), *DOT), z=1460)
        parts.extend([lid, knob])

    return s3d.assembly("sd_birdhouse_arbor_teapot_whimsical_post", *parts)
