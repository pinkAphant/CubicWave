"""litter_soda_can_crushed — stomped crumpled aluminium soda can (88x68x34 mm).

Three jagged accordion-folded facets(8) discs: bright `aluminium` (#C8CCD0) crushed rim
sections at each end pinching a blue `painted_metal` (#2A5FA8) label mid-disc, all tilted
and offset like a stomped can lying flat on the curb. Dynamic physics prop, 0.1 kg.
"""
import sand3d as s3d

ALU = ("aluminium", "#C8CCD0")
BLUE = ("painted_metal", "#2A5FA8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "crushed_can_mid",
    "mass_kg": {"crushed_can_mid": 0.1},
    "root_extras": {"propRole": "litter_soda_can_crushed", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    with s3d.facets(8):
        rim_a = s3d.material(
            s3d.at(s3d.cylinder("crushed_can_rim_a", 68, 24), x=-10, ry=8, z=0), *ALU)
        mid = s3d.material(
            s3d.at(s3d.cylinder("crushed_can_mid", 60, 26), y=4, ry=6, z=0), *BLUE)
        rim_b = s3d.material(
            s3d.at(s3d.cylinder("crushed_can_rim_b", 68, 24), x=10, ry=-8, z=0), *ALU)
    return s3d.assembly("litter_soda_can_crushed", rim_a, mid, rim_b)
