"""Giant foil LOVE balloon marquee with weighted crossbar base."""
import sand3d as s3d

PLASTIC = ("plastic", "#EAE6EC")
ROSE = ("glossy_plastic", "#E8A4B8")
GOLD = ("glossy_plastic", "#D4AF37")

LETTER_W = 320
LETTER_H = 850
LETTER_D = 120
GAP = 40


def build():
    parts = []
    # Weighted crossbar base at z=0
    base_bar = s3d.at(
        s3d.material(s3d.box("marquee_base_bar", 1650, 320, 40), *PLASTIC),
        z=0,
    )
    parts.append(base_bar)

    letters = ["L", "O", "V", "E"]
    total_w = 4 * LETTER_W + 3 * GAP
    x0 = -total_w // 2 + LETTER_W // 2

    with s3d.facets(8):
        for idx, ch in enumerate(letters):
            lx = x0 + idx * (LETTER_W + GAP)
            # Vertical stem connecting base to letter
            stem = s3d.at(
                s3d.material(s3d.box(f"letter_stem_{ch}", 24, 24, 120), *GOLD),
                x=lx,
                z=40,
            )
            # Letter balloon body
            body = s3d.at(
                s3d.material(s3d.box(f"letter_balloon_{ch}", LETTER_W, LETTER_D, LETTER_H), *ROSE),
                x=lx,
                z=160,
            )
            parts.extend([stem, body])

    return s3d.assembly("sd_balloon_bouquet_giant_mylar_love_letters", *parts)
