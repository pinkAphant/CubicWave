"""Desktop podcast condenser microphone on articulated scissor arm."""
import sand3d as s3d

BASE_METAL = ("painted_metal", "#23262A")
ARM_METAL = ("painted_metal", "#31353B")
STEEL = ("brushed_steel", "#C4C9CF")
FOAM = ("foam", "#2C3036")
GOLD = ("brass", "#D6A84C")


def build():
    parts = []

    with s3d.facets(8):
        desk_base = s3d.at(
            s3d.material(s3d.cylinder("desk_base", 180, 24), *BASE_METAL),
            x=0,
            y=14,
            z=0,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("base_stem", 28, 76), *BASE_METAL),
            x=0,
            y=14,
            z=24,
        )
        parts.extend([desk_base, stem])

        bar_a = s3d.at(
            s3d.material(s3d.box("scissor_bar_lower", 14, 14, 185), *ARM_METAL),
            x=-12,
            y=0,
            z=95,
            rx=20,
        )
        bar_b = s3d.at(
            s3d.material(s3d.box("scissor_bar_upper", 14, 14, 185), *ARM_METAL),
            x=12,
            y=0,
            z=95,
            rx=20,
        )
        elbow = s3d.at(
            s3d.material(s3d.cylinder("arm_elbow", 24, 34), *BASE_METAL),
            x=-17,
            y=-58,
            z=260,
            ry=90,
        )
        upper_arm = s3d.at(
            s3d.material(s3d.box("upper_scissor_arm", 18, 16, 120), *ARM_METAL),
            x=0,
            y=-55,
            z=265,
            rx=40,
        )
        shock_ring = s3d.at(
            s3d.material(s3d.torus("shock_mount_ring", 56, 12), *BASE_METAL),
            x=0,
            y=-100,
            z=320,
        )
        mic_body = s3d.at(
            s3d.material(s3d.cylinder("condenser_mic_body", 48, 132), *STEEL),
            x=0,
            y=-100,
            z=288,
        )
        mic_capsule = s3d.at(
            s3d.material(s3d.cylinder("mic_capsule_band", 50, 26), *GOLD),
            x=0,
            y=-100,
            z=374,
        )
        pop_gooseneck = s3d.at(
            s3d.material(s3d.cylinder("pop_filter_stem", 10, 60), *BASE_METAL),
            x=0,
            y=-98,
            z=335,
            rx=65,
        )
        pop_filter = s3d.at(
            s3d.material(s3d.cylinder("pop_filter_disc", 98, 12), *FOAM),
            x=0,
            y=-138,
            z=365,
            rx=90,
        )

        arm_group = s3d.group(
            "scissor_arm_group",
            bar_a,
            bar_b,
            elbow,
            upper_arm,
            shock_ring,
            mic_body,
            mic_capsule,
            pop_gooseneck,
            pop_filter,
        )

    hinge = s3d.joint(
        "arm_hinge",
        arm_group,
        on=s3d.bbox(stem, "+Z"),
        kind="revolute",
        axis="X",
        range=(-35, 35),
    )

    return s3d.assembly("inst_mic_condenser_desk", *parts, hinge)
