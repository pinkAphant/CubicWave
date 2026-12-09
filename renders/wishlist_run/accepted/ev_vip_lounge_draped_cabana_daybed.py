"""Four-poster oak poolside VIP cabana daybed with sheer tie-back drapes."""
import sand3d as s3d

OAK = ("oak", "#865A34")
FABRIC = ("fabric", "#F4F0E8")
VELVET = ("velvet", "#2E6E6E")
BRASS = ("brass", "#D8A84E")

W, D, H = 2150, 1850, 2100


def build():
    parts = []
    # Four-poster oak frame seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"cabana_post_{sx}_{sy}", 90, 90, H), *OAK),
                x=sx * (W // 2 - 45),
                y=sy * (D // 2 - 45),
                z=0,
            )
            parts.append(post)

    # Top canopy frame beams
    beam_f = s3d.at(s3d.material(s3d.box("canopy_beam_f", W, 90, 90), *OAK), y=-(D // 2 - 45), z=H - 90)
    beam_b = s3d.at(s3d.material(s3d.box("canopy_beam_b", W, 90, 90), *OAK), y=(D // 2 - 45), z=H - 90)
    beam_l = s3d.at(s3d.material(s3d.box("canopy_beam_l", 90, D - 180, 90), *OAK), x=-(W // 2 - 45), z=H - 90)
    beam_r = s3d.at(s3d.material(s3d.box("canopy_beam_r", 90, D - 180, 90), *OAK), x=(W // 2 - 45), z=H - 90)
    parts.extend([beam_f, beam_b, beam_l, beam_r])

    # Plush mattress pad + teal velvet bolster pillows
    base_frame = s3d.at(s3d.material(s3d.box("daybed_base", W - 180, D - 180, 220), *OAK), z=180)
    mattress = s3d.at(s3d.material(s3d.box("mattress_pad", W - 220, D - 220, 180), *FABRIC), z=400)
    parts.extend([base_frame, mattress])

    for i, px in enumerate((-620, 620)):
        bolster = s3d.at(
            s3d.material(s3d.box(f"velvet_bolster_{i}", 340, 340, 220), *VELVET),
            x=px,
            y=D // 2 - 320,
            z=580,
        )
        parts.append(bolster)

    # Sheer fabric tie-back drapes on left and right sides
    for sx in (-1, 1):
        drape = s3d.at(
            s3d.material(s3d.box(f"sheer_drape_{sx}", 120, D - 260, 1420), *FABRIC),
            x=sx * (W // 2 - 110),
            z=420,
        )
        tie = s3d.at(
            s3d.material(s3d.box(f"drape_tie_{sx}", 140, 220, 60), *BRASS),
            x=sx * (W // 2 - 110),
            z=1080,
        )
        parts.extend([drape, tie])

    return s3d.assembly("ev_vip_lounge_draped_cabana_daybed", *parts)
