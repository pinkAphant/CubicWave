"""Carved eucalyptus didgeridoo upright in a weighted wooden ring stand."""
import sand3d as s3d

OAK = ("oak", "#7A4824")
WALNUT = ("walnut", "#4E301B")
STEEL = ("steel", "#23262C")
BAND = ("painted_metal", "#C9432E")


def build():
    parts = []
    with s3d.facets(8):
        # Weighted steel base disc seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("didgeridoo_base", 260, 24), *STEEL), z=0)
        # Carved oak flared conical tube (z=24..1224)
        tube = s3d.at(s3d.material(s3d.cone("didgeridoo_tube", 110, 1200, d2=164), *OAK), z=24)
        # Walnut mouth rim at top (z=1224..1240)
        rim = s3d.at(s3d.material(s3d.cylinder("didgeridoo_mouth_rim", 172, 16), *WALNUT), z=1224)
        # Painted decorative bands
        band1 = s3d.at(s3d.material(s3d.cylinder("didgeridoo_band_220", 126, 24), *BAND), z=220)
        band2 = s3d.at(s3d.material(s3d.cylinder("didgeridoo_band_680", 146, 24), *BAND), z=680)
        parts.extend([base, tube, rim, band1, band2])

    return s3d.assembly("hobby_didgeridoo_stand_carved", *parts)
