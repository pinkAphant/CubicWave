"""Sculpted brass twin-faucet cobra draft beer tower on marble drip plinth."""
import sand3d as s3d

MARBLE = ("marble", "#2E3236")
STEEL = ("brushed_steel", "#C4CCD2")
BRASS = ("brass", "#D6A84A")
WALNUT = ("walnut", "#5A3922")


def build():
    parts = []
    # Beveled dark marble plinth (240 x 260 x 36) at z=0..36
    plinth = s3d.at(
        s3d.material(s3d.box("cobra_marble_plinth", 240, 260, 36), *MARBLE),
        z=0,
    )
    # Stainless drip grate stepped on front
    grate = s3d.at(
        s3d.material(s3d.box("cobra_drip_grate", 200, 110, 10), *STEEL),
        y=-60,
        z=34,
    )
    parts.extend([plinth, grate])

    # Faceted flared brass cobra-head pedestal neck rising to z=340
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(96), y=50, z=36)
        r1 = s3d.at(s3d.circle(68), y=50, z=190)
        r2 = s3d.at(s3d.ellipse(170, 110), y=40, z=290)
        r3 = s3d.at(s3d.ellipse(190, 120), y=20, z=340)
        neck = s3d.material(s3d.loft("cobra_brass_neck", r0, r1, r2, r3), *BRASS)
        parts.append(neck)

    # Twin curved brass faucets with turned walnut tap levers reaching z=420
    with s3d.facets(8):
        for side, fx in [("left", -48), ("right", 48)]:
            faucet = s3d.at(
                s3d.material(s3d.cylinder(f"cobra_faucet_{side}", 24, 70), *BRASS),
                x=fx,
                y=10,
                z=310,
                rx=90,
            )
            spout = s3d.at(
                s3d.material(s3d.cylinder(f"cobra_spout_{side}", 16, 42), *BRASS),
                x=fx,
                y=-52,
                z=268,
            )
            lever = s3d.at(
                s3d.material(s3d.cone(f"cobra_tap_lever_{side}", 18, 96, d2=32), *WALNUT),
                x=fx,
                y=-40,
                z=324,
            )
            parts.extend([faucet, spout, lever])

    return s3d.assembly("bar_beer_tap_cobra_2", *parts)
