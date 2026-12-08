"""Twin-bed soda-lime CO2 scrubber canister bank seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
HOPPER = ("painted_metal", "#D4CFC4")
VALVE = ("brushed_steel", "#969CA2")


def build():
    parts = []
    # Steel skid frame (960 x 540 x 80 at z=0)
    skid = s3d.at(s3d.material(s3d.box("scrubber_skid_frame", 960, 540, 80), *STEEL), z=0)
    parts.append(skid)

    # Two tall vertical hopper cylinders
    with s3d.facets(16):
        for i, cx in enumerate((-240, 240)):
            hopper = s3d.at(s3d.material(s3d.cylinder(f"scrubber_hopper_{i}", 340, 1240), *HOPPER), x=cx, z=80)
            cap = s3d.at(s3d.material(s3d.cylinder(f"scrubber_cap_{i}", 360, 60), *VALVE), x=cx, z=1320)
            parts.extend([hopper, cap])

    # Crossover valves linking the two hoppers
    cross_pipe = s3d.at(s3d.material(s3d.box("scrubber_crossover_pipe", 480, 48, 48), *VALVE), z=1180)
    cross_manifold = s3d.at(s3d.material(s3d.box("scrubber_cross_manifold", 120, 120, 120), *VALVE), z=1140)
    parts.extend([cross_pipe, cross_manifold])

    return s3d.assembly("airlock_co2_absorber_bank", *parts)
