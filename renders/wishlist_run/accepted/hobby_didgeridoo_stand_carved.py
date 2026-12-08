"""Carved eucalyptus didgeridoo upright in a weighted wooden ring stand."""
import sand3d as s3d

OAK = ("oak", "#7A4824")
WALNUT = ("walnut", "#4E301B")
STEEL = ("steel", "#23262C")
BAND = ("painted_metal", "#C84828")


def build():
    parts = []
    with s3d.facets(8):
        # Weighted steel base ring seated at z=0
        base_ring = s3d.at(
            s3d.material(s3d.tube("didgeridoo_base_ring", 260, 190, 24), *STEEL),
            z=0,
        )
        parts.append(base_ring)

        # Flared conical oak tube (z=24..1210)
        tube = s3d.at(
            s3d.material(s3d.cone("didgeridoo_oak_tube", 110, 1186, d2=64), *OAK),
            z=24,
        )
        parts.append(tube)

        # Walnut mouth rim at top (z=1210..1240)
        mouth_rim = s3d.at(
            s3d.material(s3d.tube("didgeridoo_mouth_rim", 76, 52, 30), *WALNUT),
            z=1210,
        )
        parts.append(mouth_rim)

        # Painted bands around the tube
        for i, bz in enumerate((220, 560, 900)):
            dia = 110 - int(46 * (bz - 24) / 1186) + 8
            band = s3d.at(
                s3d.material(s3d.cylinder(f"didgeridoo_band_{i}", dia, 24), *BAND),
                z=bz,
            )
            parts.append(band)

    return s3d.assembly("hobby_didgeridoo_stand_carved", *parts)
