"""Lumbridge Swamp wide-mouth reed frog-and-eel basket (640x640x480mm)."""
import sand3d as s3d

FRAME_MAT = ('bark', '#5C472E')
ROPE_MAT = ('moss', '#4E6E3E')
ACCENT_MAT = ('fabric', '#B59C72')


def build():
    parts = []
    with s3d.facets(16):
        base = s3d.cylinder("vessel_base", 435, 36)
        belly = s3d.at(s3d.sphere("vessel_belly", 620), z=24)
        cut_t = s3d.at(s3d.box("vessel_cut", 680, 680, 260), z=340)
        inner = s3d.at(s3d.sphere("vessel_inner", 550), z=60)
        pot = s3d.cut(belly, cut_t, inner)
        neck = s3d.at(s3d.tube("vessel_neck", 332, 256, 140), z=340)
        for i, rz in enumerate((120, 240, 360)):
            band = s3d.at(s3d.torus("woven_band_%d" % i, 624, 22), z=rz)
            parts.append(s3d.material(band, *ROPE_MAT))
        parts.extend([s3d.material(base, *FRAME_MAT), s3d.material(pot, *FRAME_MAT), s3d.material(neck, *ACCENT_MAT)])
    return s3d.assembly("fishing_swamp_basket", *parts)
