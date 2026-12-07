"""Open 3-slot multi-guitar studio floor rack in black steel and foam."""
import sand3d as s3d

STEEL = ("steel", "#24272C")
FOAM = ("foam", "#3A3E45")
RUBBER = ("rubber", "#1B1D21")

W = 620
D = 420
H = 740


def build():
    parts = []

    with s3d.facets(6):
        for sx in (-1, 1):
            x_pos = sx * (W // 2 - 14)
            base_rail = s3d.at(
                s3d.material(s3d.cylinder(f"base_rail_{sx}", 24, D - 24), *STEEL),
                x=x_pos,
                y=(D - 24) // 2,
                z=8,
                rx=90,
            )
            front_post = s3d.at(
                s3d.material(s3d.cylinder(f"front_post_{sx}", 24, 346), *STEEL),
                x=x_pos,
                y=-D // 2 + 28,
                z=14,
            )
            rear_post = s3d.at(
                s3d.material(s3d.cylinder(f"rear_post_{sx}", 24, H - 26), *STEEL),
                x=x_pos,
                y=D // 2 - 28,
                z=14,
            )
            mid_brace = s3d.at(
                s3d.material(s3d.cylinder(f"mid_brace_{sx}", 20, D - 56), *STEEL),
                x=x_pos,
                y=(D - 56) // 2,
                z=124,
                rx=90,
            )
            top_elbow = s3d.at(
                s3d.material(s3d.cylinder(f"top_elbow_{sx}", 24, 150), *STEEL),
                x=x_pos,
                y=D // 2 - 28,
                z=H - 21,
                rx=90,
            )
            parts.extend([base_rail, front_post, rear_post, mid_brace, top_elbow])

            for sy in (-1, 1):
                foot = s3d.at(
                    s3d.material(s3d.box(f"foot_cap_{sx}_{sy}", 28, 28, 16), *RUBBER),
                    x=x_pos,
                    y=sy * (D // 2 - 14),
                    z=0,
                )
                parts.append(foot)

        for ry_pos, rz_pos, name in ((-110, 124, "front_rest"), (95, 124, "rear_rest")):
            pad = s3d.at(
                s3d.material(s3d.cylinder(f"{name}_foam", 40, W - 28), *FOAM),
                x=-(W - 28) // 2,
                y=ry_pos,
                z=rz_pos,
                ry=90,
            )
            parts.append(pad)

        back_pad = s3d.at(
            s3d.material(s3d.cylinder("upper_back_foam", 38, W - 28), *FOAM),
            x=-(W - 28) // 2,
            y=D // 2 - 80,
            z=H - 21,
            ry=90,
        )
        parts.append(back_pad)

        for i, dx in enumerate((-234, -78, 78, 234)):
            divider = s3d.at(
                s3d.material(s3d.cylinder(f"neck_divider_{i}", 32, 130), *FOAM),
                x=dx,
                y=D // 2 - 70,
                z=H - 21,
                rx=90,
            )
            parts.append(divider)

    return s3d.assembly("inst_guitar_rack_3slot", *parts)
