"""Coiled orchestral brass double French horn resting in walnut felt-lined cradle."""
import sand3d as s3d

BRASS = ("brass", "#DFB246")
WALNUT = ("walnut", "#664125")
FELT = ("fabric", "#22252A")
CHROME = ("chrome", "#D4DCE0")


def build():
    parts = []
    # Walnut felt-lined tabletop cradle at z=0..90 (depth 280 mm)
    cradle_base = s3d.at(s3d.material(s3d.box("horn_cradle_base", 240, 280, 34), *WALNUT), z=0)
    cradle_l = s3d.at(s3d.material(s3d.box("horn_cradle_arm_l", 32, 180, 90), *WALNUT), x=-104, z=34)
    cradle_r = s3d.at(s3d.material(s3d.box("horn_cradle_arm_r", 32, 180, 90), *WALNUT), x=104, z=34)
    felt_pad = s3d.at(s3d.material(s3d.box("horn_cradle_felt", 176, 160, 14), *FELT), z=34)
    parts.extend([cradle_base, cradle_l, cradle_r, felt_pad])

    # Twin concentric circular brass torus coils (24 mm tube dia, width 360 mm)
    with s3d.facets(12):
        outer_coil = s3d.at(
            s3d.material(s3d.torus("horn_outer_coil", 336, 24), *BRASS),
            x=0,
            z=240,
            rx=90,
        )
        inner_coil = s3d.at(
            s3d.material(s3d.torus("horn_inner_coil", 250, 22), *BRASS),
            x=0,
            y=-10,
            z=240,
            rx=90,
        )
        parts.extend([outer_coil, inner_coil])

    # Sweeping wide flared bell throat reaching z=580 and x<=+180
    with s3d.facets(12):
        bell_neck = s3d.at(
            s3d.material(s3d.cone("horn_bell_throat", 70, 220, d2=140), *BRASS),
            x=44,
            y=10,
            z=220,
            ry=10,
        )
        bell_flare = s3d.at(
            s3d.material(s3d.cone("horn_bell_flare", 136, 150, d2=240), *BRASS),
            x=56,
            y=10,
            z=430,
        )
        parts.extend([bell_neck, bell_flare])

    # Valve bridge connecting coil & rotary valves
    valve_bridge = s3d.at(s3d.material(s3d.box("horn_valve_bridge", 260, 18, 18), *BRASS), y=0, z=231)
    parts.append(valve_bridge)

    # Central cluster of 3 rotary valve drums + chrome finger spatulas + leadpipe
    with s3d.facets(8):
        for i in range(3):
            vx = -38 + i * 38
            valve = s3d.at(
                s3d.material(s3d.cylinder(f"horn_rotary_valve_{i + 1}", 32, 46), *BRASS),
                x=vx,
                y=20,
                z=240,
                rx=90,
            )
            spatula = s3d.at(
                s3d.material(s3d.box(f"horn_valve_spatula_{i + 1}", 16, 44, 12), *CHROME),
                x=vx,
                y=-26,
                z=250,
            )
            parts.extend([valve, spatula])

        leadpipe = s3d.at(
            s3d.material(s3d.cylinder("horn_leadpipe", 16, 170), *BRASS),
            x=-110,
            y=-10,
            z=260,
            ry=-16,
        )
        parts.append(leadpipe)

    return s3d.assembly("inst_french_horn_stand", *parts)
