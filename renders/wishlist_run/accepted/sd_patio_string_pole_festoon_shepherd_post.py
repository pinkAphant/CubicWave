"""Single shepherd-crook patio light pole with three dangling globe bulbs."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7D80")
STEEL = ("steel", "#22252A")
LIGHT = ("light", "#FFE088")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 14.0},
    "root_extras": {"propRole": "patio_string_pole", "socketType": "floor", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("body", 380, 48), *CONCRETE), z=0)
        parts.append(base)

        # Vertical mast rising to z=2200
        mast = s3d.at(s3d.material(s3d.cylinder("steel_mast", 44, 2152), *STEEL), z=48)
        parts.append(mast)

        # Curved shepherd crook arm at top (z=2200..2350)
        with s3d.facets(8):
            crook = s3d.wire("crook_arm", [(0, 0, 2200), (0, 0, 2280), (0, -60, 2330), (0, -140, 2330), (0, -200, 2280), (0, -200, 2200)], 24)
            crook = s3d.material(crook, *STEEL)
            parts.append(crook)

        # Dangling cluster of three globe bulbs
        for i, (bx, by, bz) in enumerate([(-45, -140, 2080), (0, -200, 2040), (45, -140, 2080)]):
            cord = s3d.at(s3d.material(s3d.cylinder(f"cord_{i}", 10, 120), *STEEL), x=bx, y=by, z=bz + 40)
            bulb = s3d.at(s3d.material(s3d.sphere(f"bulb_{i}", 80), *LIGHT), x=bx, y=by, z=bz)
            parts.extend([cord, bulb])

    return s3d.assembly("sd_patio_string_pole_festoon_shepherd_post", *parts)
