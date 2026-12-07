"""Vintage walnut and crimson-brass rambutan gramophone with vinyl turntable, tonearm, and flared spiky horn."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3620")
CRIMSON = ("painted_metal", "#B61E3A")
BRASS = ("brass", "#D6AA42")
RUBBER = ("rubber", "#1E1F22")


def build():
    parts = []
    # Stepped walnut plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("gramophone_plinth", 340, 340, 110), *WALNUT), z=0)
    trim = s3d.at(s3d.material(s3d.box("plinth_trim", 360, 360, 24), *BRASS), z=110)
    parts.extend([plinth, trim])

    with s3d.facets(12):
        # Turntable platter & vinyl record (clear of rear bracket)
        platter = s3d.at(s3d.material(s3d.cylinder("turntable_platter", 240, 22), *BRASS), x=0, y=-36, z=134)
        record = s3d.at(s3d.material(s3d.cylinder("vinyl_record", 220, 12), *RUBBER), x=0, y=-36, z=156)
        spindle = s3d.at(s3d.material(s3d.cylinder("center_spindle", 16, 26), *BRASS), x=0, y=-36, z=168)

        # Rear horn bracket & curved neck
        bracket = s3d.at(s3d.material(s3d.box("horn_bracket", 60, 60, 140), *BRASS), x=0, y=130, z=134)
        neck = s3d.at(s3d.material(s3d.cylinder("horn_neck", 44, 106), *BRASS), x=0, y=130, z=274)

        # Flared open crimson horn (hollowed cone cavity)
        horn_outer = s3d.at(s3d.cone("horn_outer", 68, 220, d2=300), x=0, y=130, z=380)
        horn_inner = s3d.at(s3d.cone("horn_inner_cut", 44, 210, d2=272), x=0, y=130, z=396)
        horn = s3d.material(s3d.cut(horn_outer, horn_inner), *CRIMSON)

        # Brass spikes crowning the horn rim
        parts.extend([platter, record, spindle, bracket, neck, horn])
        for i, (sx, sy) in enumerate([(-130, 130), (130, 130), (0, 0), (0, 260)]):
            spike = s3d.at(
                s3d.material(s3d.cone(f"horn_spike_{i}", 28, 52, d2=12), *BRASS),
                x=sx,
                y=sy,
                z=600,
            )
            parts.append(spike)

    return s3d.assembly("rmb_spined_gramophone", *parts)
