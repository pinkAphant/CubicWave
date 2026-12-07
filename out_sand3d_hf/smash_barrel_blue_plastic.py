"""smash_barrel_blue_plastic: smashable blue HDPE 200L plastic chemical/rain barrel at z=0 (580x580x910mm).

Slightly barreled blue plastic drum (d=560, facets(12)) with twin molded circumferential grip channels cut at z=280 and z=560, a rubber base ring seated at z=0, a sealed black plastic clamp-ring top rim (z=848..906), and twin threaded top caps (z=896..910).
"""
import sand3d as s3d

BLUE = ("plastic", "#2456A8")
BLACK = ("glossy_plastic", "#101216")
RUBBER = ("rubber", "#1A1C1E")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barrel_blue_plastic",
    "mass_kg": {"smash_barrel_blue_plastic": 11.0},
    "root_extras": {"propRole": "smashable_barrel", "socketType": "prop", "contactDots": []},
}


def build():
    with s3d.facets(12):
        body = s3d.material(s3d.cylinder("barrel_body", 560, 856), *BLUE)
        s3d.at(body, z=4)

        grip_low = s3d.material(s3d.cylinder("grip_rib_low", 580, 26), *BLUE)
        s3d.at(grip_low, z=280)
        grip_high = s3d.material(s3d.cylinder("grip_rib_high", 580, 26), *BLUE)
        s3d.at(grip_high, z=560)

        clamp_ring = s3d.material(s3d.cylinder("clamp_ring_top", 580, 58), *BLACK)
        s3d.at(clamp_ring, z=848)

    with s3d.facets(8):
        base_ring = s3d.material(s3d.tube("barrel_base_ring", 566, 536, 14), *RUBBER)
        s3d.at(base_ring, z=0)

        cap_l = s3d.material(s3d.cylinder("threaded_cap_l", 110, 14), *BLACK)
        s3d.at(cap_l, x=-140, z=896)
        cap_r = s3d.material(s3d.cylinder("threaded_cap_r", 110, 14), *BLACK)
        s3d.at(cap_r, x=140, z=896)

    return s3d.assembly(
        "smash_barrel_blue_plastic",
        body, grip_low, grip_high, base_ring, clamp_ring, cap_l, cap_r)
