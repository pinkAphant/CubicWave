"""Channel-tufted velvet club booth banquette on walnut kickbase."""
import sand3d as s3d

W, D, H = 1850, 880, 1080
WALNUT = ("walnut", "#52321E")
VELVET = ("velvet", "#1C4868")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Recessed walnut kickbase seated at z=0
    kick = s3d.at(s3d.box("walnut_kickbase", 1730, 760, 120), z=0)
    parts.append(s3d.material(kick, *WALNUT))

    # Plush velvet seat deck (z=120..420)
    seat_deck = s3d.at(s3d.box("velvet_seat_deck", W, D, 300), z=120)
    parts.append(s3d.material(seat_deck, *VELVET))

    # Tall-back channel-tufted velvet backrest (z=420..1080)
    backrest = s3d.at(s3d.box("velvet_tall_backrest", W, 220, 660), y=330, z=420)
    parts.append(s3d.material(backrest, *VELVET))

    # 5 vertical channel tufting rolls along backrest
    with s3d.facets(8):
        for i in range(5):
            cx = -720 + i * 360
            roll = s3d.at(s3d.cylinder(f"velvet_channel_roll_{i}", 110, 620), x=cx, y=210, z=440)
            parts.append(s3d.material(roll, *VELVET))

    # Brass kickbase trim strip
    trim = s3d.at(s3d.box("brass_kickbase_trim", 1750, 780, 24), z=110)
    parts.append(s3d.material(trim, *BRASS))

    return s3d.assembly("ev_vip_lounge_plush_velvet_banquette", *parts)
