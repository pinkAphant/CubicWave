"""Karamja woven reed karambwan vessel with tapered neck (460x460x560mm)."""
import sand3d as s3d

FRAME_MAT = ('pine', '#B08A52')
ROPE_MAT = ('bark', '#6B4E30')
ACCENT_MAT = ('fabric', '#C7B084')


def build():
    parts = []
    with s3d.facets(16):
        base = s3d.cylinder("vessel_base", 312, 36)
        belly = s3d.at(s3d.sphere("vessel_belly", 440), z=24)
        cut_t = s3d.at(s3d.box("vessel_cut", 500, 500, 260), z=420)
        inner = s3d.at(s3d.sphere("vessel_inner", 370), z=60)
        pot = s3d.cut(belly, cut_t, inner)
        neck = s3d.at(s3d.tube("vessel_neck", 239, 184, 140), z=420)
        for i, rz in enumerate((120, 240, 360)):
            band = s3d.at(s3d.torus("woven_band_%d" % i, 444, 22), z=rz)
            parts.append(s3d.material(band, *ROPE_MAT))
        parts.extend([s3d.material(base, *FRAME_MAT), s3d.material(pot, *FRAME_MAT), s3d.material(neck, *ACCENT_MAT)])
    return s3d.assembly("fishing_karambwan_vessel", *parts)
