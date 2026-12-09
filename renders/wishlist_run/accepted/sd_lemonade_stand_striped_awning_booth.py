"""Classic striped wooden lemonade stand with awning, pitcher, and cups."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
YELLOW = ("fabric", "#FFE032")
WHITE = ("fabric", "#FFFFFF")
GLASS = ("glass", "#E2F2F8")
PLASTIC = ("plastic", "#FFE032")
LEMON = ("foam", "#F5D442")

WIDTH = 1250
DEPTH = 680
HEIGHT = 1980


def build():
    parts = []
    # White-painted plank counter (1250 x 680 x 920 at z=0)
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"counter_apron_{sy}", WIDTH, 36, 880), *PINE), y=sy * (DEPTH // 2 - 18), z=0))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"counter_side_{sx}", 36, DEPTH - 72, 880), *PINE), x=sx * (WIDTH // 2 - 18), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH, DEPTH, 40), *PINE), z=880))

    # Four corner posts (z=920..1920)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 48, 48, 1000), *PINE), x=sx * (WIDTH // 2 - 48), y=sy * (DEPTH // 2 - 48), z=920))

    # Striped yellow & white fabric awning (z=1860..1980)
    for i in range(5):
        stripe_mat = YELLOW if i % 2 == 0 else WHITE
        sx_pos = -450 + i * 225
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 225, DEPTH, 120), *stripe_mat), x=sx_pos, z=HEIGHT - 120))

    # Glass pitcher & stacked plastic cups on counter
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pitcher_body", 160, 220), *GLASS), x=-280, y=40, z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lemon_juice", 144, 140), *LEMON), x=-280, y=40, z=924))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cup_stack_1", 90, 180), *PLASTIC), x=260, y=40, z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cup_stack_2", 90, 180), *PLASTIC), x=380, y=40, z=920))

    return s3d.assembly("sd_lemonade_stand_striped_awning_booth", *parts)
