"""Rolling wire caddy stacked with 8 nested plastic bodega hand baskets."""
import sand3d as s3d

CHROME = ("chrome", "#CDD4DA")
RUBBER = ("rubber", "#22252A")
RED = ("plastic", "#D43830")
DARK = ("plastic", "#25282E")


def build():
    parts = []
    # 4 small black rubber casters at z=0 (spans y=-180..+180 = 360 mm)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                cy = -156 if sy < 0 else 180
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 60, 24), *RUBBER),
                        x=sx * 210,
                        y=cy,
                        z=30,
                        rx=90,
                    )
                )

    # Tubular chrome rectangular base frame + twin side guide rods rising to z=780
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base_f", 460, 24, 24), *CHROME), y=-156, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base_b", 460, 24, 24), *CHROME), y=156, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base_l", 24, 288, 24), *CHROME), x=-218, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base_r", 24, 288, 24), *CHROME), x=218, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("guide_rod_l", 24, 24, 710), *CHROME), x=-226, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("guide_rod_r", 24, 24, 710), *CHROME), x=226, z=70))

    # 8 nested flared red plastic basket rims staggered every 65 mm vertically (stepped width to avoid coplanar walls)
    for i in range(8):
        bz = 110 + i * 65
        bw = 440 - i * 4
        bd = 300 - i * 4
        rim = s3d.at(
            s3d.material(s3d.box(f"nested_basket_{i}", bw, bd, 72), *RED),
            z=bz,
        )
        parts.append(rim)

    # Top basket folded dark plastic handle loops reaching z=820
    parts.append(s3d.at(s3d.material(s3d.box("top_handle_l", 20, 220, 185), *DARK), x=-196, z=635))
    parts.append(s3d.at(s3d.material(s3d.box("top_handle_r", 20, 220, 185), *DARK), x=196, z=635))

    return s3d.assembly("bodega_hand_basket_stack", *parts)
