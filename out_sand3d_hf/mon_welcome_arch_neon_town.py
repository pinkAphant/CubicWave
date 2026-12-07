"""Retro mid-century steel truss town welcome arch with neon marquee."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9E9F")
STEEL = ("steel", "#4A525C")
MARQUEE = ("painted_metal", "#1E3A54")
CYAN = ("light", "#38E8FF")
PINK = ("light", "#FF66B2")
CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []

    # Twin tapered steel lattice pylons at x=+-3900 on concrete crash-curb pedestals
    for sx in (-1, 1):
        px = sx * 3900
        pedestal = s3d.at(
            s3d.material(s3d.box(f"crash_curb_pedestal_{sx}", 1200, 1200, 800), *CONCRETE),
            x=px,
            y=0,
            z=0,
        )
        parts.append(pedestal)

        for cx_off in (-320, 320):
            for cy_off in (-320, 320):
                chord = s3d.at(
                    s3d.material(s3d.box(f"pylon_chord_{sx}_{cx_off}_{cy_off}", 90, 90, 4200), *STEEL),
                    x=px + cx_off,
                    y=cy_off,
                    z=790,
                )
                parts.append(chord)

        for bz in (1400, 2400, 3400, 4400):
            ring = s3d.at(
                s3d.material(s3d.box(f"pylon_brace_{sx}_{bz}", 720, 720, 75), *STEEL),
                x=px,
                y=0,
                z=bz,
            )
            parts.append(ring)

    # Overhead steel lattice truss spanning z=4500..5900
    for bz in (4550, 5650):
        truss_chord = s3d.at(
            s3d.material(s3d.box(f"truss_chord_{bz}", 8600, 720, 110), *STEEL),
            x=0,
            y=0,
            z=bz,
        )
        parts.append(truss_chord)

    for bx in range(-3600, 3601, 900):
        post = s3d.at(
            s3d.material(s3d.box(f"truss_web_{bx}", 80, 680, 1120), *STEEL),
            x=bx,
            y=0,
            z=4600,
        )
        parts.append(post)

    # Bold painted_metal marquee backing panels + cyan & warm-pink neon light tubing
    marquee = s3d.at(
        s3d.material(s3d.box("marquee_panel", 6200, 860, 880), *MARQUEE),
        x=0,
        y=0,
        z=4700,
    )
    cyan_top = s3d.at(
        s3d.material(s3d.box("neon_cyan_top", 6000, 940, 55), *CYAN),
        x=0,
        y=0,
        z=5520,
    )
    pink_bot = s3d.at(
        s3d.material(s3d.box("neon_pink_bot", 6000, 940, 55), *PINK),
        x=0,
        y=0,
        z=4760,
    )
    cyan_mid = s3d.at(
        s3d.material(s3d.box("neon_cyan_text_bar", 4400, 940, 140), *CYAN),
        x=0,
        y=0,
        z=5080,
    )
    parts.extend([marquee, cyan_top, pink_bot, cyan_mid])

    # Starburst chrome finial crest at z=6200
    finial_stem = s3d.at(
        s3d.material(s3d.box("finial_stem", 90, 90, 440), *CHROME),
        x=0,
        y=0,
        z=5740,
    )
    parts.append(finial_stem)
    for angle, thick in ((0, 48), (45, 40), (90, 32), (135, 24)):
        ray = s3d.at(
            s3d.material(s3d.box(f"starburst_ray_{angle}", 560, thick, 48), *CHROME),
            x=0,
            y=0,
            z=5920,
            ry=angle,
        )
        parts.append(ray)

    return s3d.assembly("mon_welcome_arch_neon_town", *parts)
