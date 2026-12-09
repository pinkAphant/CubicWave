"""Salvaged stamped steel car fuel tank with flanged two-half pan and filler neck."""
import sand3d as s3d

STEEL = ("steel", "#64483A")


def build():
    parts = []
    # Flanged two-half pan (860 x 680 x 220)
    lower_pan = s3d.at(s3d.material(s3d.box("tank_lower_pan", 860, 680, 110), *STEEL), z=0)
    upper_pan = s3d.at(s3d.material(s3d.box("tank_upper_pan", 840, 660, 110), *STEEL), z=110)
    parts.extend([lower_pan, upper_pan])

    # Bent filler neck pipe + sender ring on top
    with s3d.facets(10):
        neck = s3d.at(s3d.material(s3d.cylinder("filler_neck", 64, 120), *STEEL), x=260, y=140, z=220)
        sender = s3d.at(s3d.material(s3d.cylinder("sender_ring", 140, 24), *STEEL), x=-220, y=-120, z=220)
        parts.extend([neck, sender])

    return s3d.assembly("junkyard_rusted_fuel_tank", *parts)
