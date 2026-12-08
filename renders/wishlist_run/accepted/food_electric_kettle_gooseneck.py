"""Matte-black variable-temp gooseneck pour-over kettle on power base."""
import sand3d as s3d

BLACK = ("painted_metal", "#1E2024")
WALNUT = ("walnut", "#5A3820")
BLUE = ("light", "#42B8FF")


def build():
    parts = []
    with s3d.facets(8):
        # Power base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("kettle_power_base", 180, 24), *BLACK), z=0)
        readout = s3d.at(s3d.material(s3d.box("temp_readout", 48, 12, 14), *BLUE), y=-86, z=6)
        # Conical kettle body
        body = s3d.at(s3d.material(s3d.cone("kettle_body", 164, 148, d2=124), *BLACK), z=24)
        lid = s3d.at(s3d.material(s3d.cylinder("kettle_lid", 128, 14), *BLACK), z=172)
        knob = s3d.at(s3d.material(s3d.cylinder("walnut_knob", 36, 24), *WALNUT), z=186)
        # Long S-curved gooseneck spout
        spout_1 = s3d.at(s3d.material(s3d.cylinder("gooseneck_lower", 22, 110), *BLACK), x=-68, z=60, ry=-24)
        spout_2 = s3d.at(s3d.material(s3d.cylinder("gooseneck_upper", 18, 96), *BLACK), x=-108, z=156, ry=18)
        # Arched walnut handle
        h_post_1 = s3d.at(s3d.material(s3d.box("handle_post_1", 16, 16, 110), *WALNUT), x=72, z=64)
        h_post_2 = s3d.at(s3d.material(s3d.box("handle_post_2", 16, 16, 110), *WALNUT), x=118, z=64)
        h_top = s3d.at(s3d.material(s3d.box("handle_top", 62, 18, 16), *WALNUT), x=95, z=174)
        parts.extend([base, readout, body, lid, knob, spout_1, spout_2, h_post_1, h_post_2, h_top])
    return s3d.assembly("food_electric_kettle_gooseneck", *parts)
