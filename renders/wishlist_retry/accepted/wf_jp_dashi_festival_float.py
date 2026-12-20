"""Two-story wheeled dashi matsuri festival float with timber carriage and lantern stage."""
import sand3d as s3d

OAK = ("oak", "#5A3520")
CRIMSON = ("fabric", "#B81D24")
GOLD = ("brass", "#D4A446")
LANTERN = ("light", "#FFD25A")
IRON = ("steel", "#2E3238")

WHEEL_D = 620
CARRIAGE_W = 2600
CARRIAGE_D = 1300


def build():
    parts = []
    # Four solid wooden wheels seated at z=0
    with s3d.facets(12):
        for wx in (-1080, 1080):
            for wy_pos, wy_neg in ((-680, -620), (680, 620)):
                pass
        for side, wy in (("front", -680), ("rear", 680)):
            for sx in (-1080, 1080):
                tag = f"{side}_{sx}"
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{tag}", WHEEL_D, 90), *OAK),
                    x=sx - 45,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                hub = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_hub_{tag}", 140, 110), *IRON),
                    x=sx - 55,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                parts.extend([wheel, hub])

    # Carved oak timber carriage (z = 520 .. 1120)
    carriage = s3d.at(
        s3d.material(s3d.box("timber_carriage", CARRIAGE_W, CARRIAGE_D, 600), *OAK),
        z=520,
    )
    parts.append(carriage)

    # Red brocade curtains draped along lower sides
    for side, cy in (("front", -665), ("rear", 665)):
        curtain = s3d.at(
            s3d.material(s3d.box(f"brocade_curtain_{side}", CARRIAGE_W - 200, 30, 420), *CRIMSON),
            y=cy,
            z=560,
        )
        parts.append(curtain)

    # Upper lantern stage (z = 1120 .. 2950)
    upper_deck = s3d.at(
        s3d.material(s3d.box("upper_stage_deck", 2200, 1080, 120), *OAK),
        z=1120,
    )
    parts.append(upper_deck)

    with s3d.facets(8):
        for px in (-960, 960):
            for py in (-440, 440):
                post = s3d.at(
                    s3d.material(s3d.cylinder(f"stage_post_{px}_{py}", 90, 1200), *OAK),
                    x=px,
                    y=py,
                    z=1240,
                )
                parts.append(post)

    upper_canopy = s3d.at(
        s3d.material(s3d.box("upper_crimson_canopy", 2400, 1200, 180), *CRIMSON),
        z=2440,
    )
    parts.append(upper_canopy)

    # Hanging golden lanterns
    with s3d.facets(8):
        for lx in (-720, 0, 720):
            lantern = s3d.at(
                s3d.material(s3d.cylinder(f"golden_lantern_{lx}", 220, 280), *LANTERN),
                x=lx,
                y=-560,
                z=2160,
            )
            parts.append(lantern)

    return s3d.assembly("wf_jp_dashi_festival_float", *parts)
