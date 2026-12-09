"""Easter pastel macaron candy bar cart with striped awning and jellybean jars."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
OAK = ("oak", "#B88A52")
PINK = ("fabric", "#F4A8C8")
WHITE = ("fabric", "#FFFFFF")
MINT = ("fabric", "#A8E6CF")
GLASS = ("glass", "#E2F2F8")
CANDY = ("glossy_plastic", "#FFB7C5")


def build():
    parts = []
    # 4 oak wheels at z=0..140 (ry=90 centers Z at z=0)
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-420, -230), (420, -230), (-420, 230), (420, 230))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{i}", 140, 40), *OAK), x=wx, y=wy, z=70, ry=90))

    # Cart body z=120..860
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 920, 480, 740), *PINE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("cart_counter", 980, 540, 40), *OAK), z=860))

    # 3 pastel jellybean apothecary jars on counter (z=900..1140)
    with s3d.facets(8):
        for i, jx in enumerate((-280, 0, 280)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candy_jar_{i}", 160, 240), *GLASS), x=jx, y=0, z=900))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candy_fill_{i}", 130, 140), *CANDY), x=jx, y=0, z=910))

    # 4 corner posts (z=900..1520)
    for i, (px, py) in enumerate(((-440, -230), (440, -230), (-440, 230), (440, 230))):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{i}", 40, 40, 620), *OAK), x=px, y=py, z=900))

    # Striped pink & white fabric awning (z=1520..1650)
    for i in range(6):
        mat = PINK if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 163, 540, 130), *mat), x=-407 + i * 163, z=1520))

    return s3d.assembly("sd_spring_tea_cart_macaron_candy_bar_cart", *parts)
