"""Three-tier stacked carved jack-o'-lantern totem on a steel rod."""
import sand3d as s3d

ORANGE = ("plastic", "#ea580c")
STEEL = ("steel", "#22252a")
GLOW = ("light", "#ffb84d")
OAK = ("oak", "#5c3a21")

WIDTH = 340
DEPTH = 340
HEIGHT = 820


def build():
    parts = []
    with s3d.facets(8):
        # Steel base plate and central rod (z=0..820)
        base_plate = s3d.at(
            s3d.material(s3d.cylinder("totem_steel_base", 180, 24), *STEEL),
            z=0,
        )
        center_rod = s3d.at(
            s3d.material(s3d.cylinder("totem_center_rod", 36, 800), *STEEL),
            z=20,
        )
        parts.extend([base_plate, center_rod])

        # Three graduated ribbed pumpkins: bottom (d=340, z=24..284), mid (d=260, z=284..524), top (d=180, z=524..744)
        tiers = [
            ("bottom", 340, 260, 24, 240),
            ("mid", 260, 200, 284, 200),
            ("top", 180, 140, 524, 160),
        ]
        for name, d_main, d_rib, z_bot, h_main in tiers:
            pumpkin = s3d.at(
                s3d.material(s3d.cylinder(f"pumpkin_{name}", d_main, h_main), *ORANGE),
                z=z_bot,
            )
            parts.append(pumpkin)

            # 4 vertical ribs reaching exact 340 mm width/depth on bottom tier
            for idx, (rx, ry) in enumerate(((0, -140), (0, 140), (-140, 0), (140, 0))):
                rib = s3d.at(
                    s3d.material(s3d.cylinder(f"pumpkin_{name}_rib_{idx}", d_rib, h_main - 20), *ORANGE),
                    x=rx,
                    y=ry,
                    z=z_bot + 10,
                )
                parts.append(rib)

            # Glowing triangular eyes & jagged grin on -Y front
            eye_l = s3d.at(
                s3d.material(s3d.wedge(f"pumpkin_{name}_eye_l", 28, 16, 28), *GLOW),
                x=-36,
                y=-(d_main // 2 - 12),
                z=z_bot + h_main - 68,
            )
            eye_r = s3d.at(
                s3d.material(s3d.wedge(f"pumpkin_{name}_eye_r", 28, 16, 28), *GLOW),
                x=36,
                y=-(d_main // 2 - 12),
                z=z_bot + h_main - 68,
            )
            mouth = s3d.at(
                s3d.material(s3d.box(f"pumpkin_{name}_grin", 96, 16, 24), *GLOW),
                x=0,
                y=-(d_main // 2 - 12),
                z=z_bot + 48,
            )
            parts.extend([eye_l, eye_r, mouth])

            # Oak stem on top of each pumpkin
            stem = s3d.at(
                s3d.material(s3d.box(f"pumpkin_{name}_stem", 28, 28, 60), *OAK),
                x=0,
                y=0,
                z=z_bot + h_main,
            )
            parts.append(stem)

    return s3d.assembly("hallow_pumpkin_totem_stack_3", *parts)
