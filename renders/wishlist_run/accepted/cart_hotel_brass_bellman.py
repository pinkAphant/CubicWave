"""Arched brass hotel bellman luggage cart with velvet deck and birdcage arch."""
import sand3d as s3d

VELVET = ("velvet", "#8A2424")
RUBBER = ("rubber", "#222428")
BRASS = ("brass", "#D4A83C")

W, D, H = 640, 1180, 1860


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 110, 48), *RUBBER),
                    x=sx * 240,
                    y=sy * 480,
                    z=0,
                )
                parts.append(caster)

    # Velvet carpeted deck (z=48..96) + rubber wrap bumper (z=40..104)
    deck = s3d.at(s3d.material(s3d.box("velvet_deck", W - 40, D - 40, 48), *VELVET), z=48)
    bumper = s3d.at(s3d.material(s3d.box("rubber_bumper", W, D, 64), *RUBBER), z=40)
    parts.extend([deck, bumper])

    # Sweeping brass birdcage arch (z=104..1860)
    with s3d.facets(10):
        for sx in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.cylinder(f"arch_post_{sx}", 36, H - 104), *BRASS),
                x=sx * 280,
                y=0,
                z=104,
            )
            parts.append(post)

        arch_top = s3d.at(
            s3d.material(s3d.cylinder("arch_top_bar", 36, 560), *BRASS),
            x=-280,
            y=0,
            z=H - 18,
            ry=90,
        )
        coat_bar = s3d.at(
            s3d.material(s3d.cylinder("coat_hanger_bar", 28, 560), *BRASS),
            x=-280,
            y=0,
            z=1560,
            ry=90,
        )
        parts.extend([arch_top, coat_bar])

    return s3d.assembly("cart_hotel_brass_bellman", *parts)
