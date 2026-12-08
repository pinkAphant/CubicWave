"""Rainbow rubber hexagonal pop-it silicone fidget tray with 19 domed bubbles."""
import sand3d as s3d

TRAY_H = 10
BUBBLE_H = 6
BUBBLE_D = 22

TRAY_MAT = ('rubber', '#E04864')
BUBBLE_MATS = [
    ('rubber', '#FF5DA2'),
    ('rubber', '#FFCA3A'),
    ('rubber', '#4CC9F0'),
    ('rubber', '#8AC926'),
    ('rubber', '#9B5DE5'),
]


def build():
    parts = []
    with s3d.facets(6):
        tray = s3d.at(
            s3d.material(s3d.extrude('hex_tray', s3d.polygon(6, 126), TRAY_H), *TRAY_MAT),
            z=0,
        )
        parts.append(tray)

        # 19 bubbles in tiered hexagonal rows (3-4-5-4-3)
        rows = [
            (-36, [-24, 0, 24]),
            (-18, [-36, -12, 12, 36]),
            (0, [-48, -24, 0, 24, 48]),
            (18, [-36, -12, 12, 36]),
            (36, [-24, 0, 24]),
        ]
        idx = 0
        for ry, xs in rows:
            for bx in xs:
                bub = s3d.at(
                    s3d.material(s3d.dome(f'pop_bubble_{idx}', BUBBLE_D, BUBBLE_H), *BUBBLE_MATS[idx % len(BUBBLE_MATS)]),
                    x=bx,
                    y=ry,
                    z=TRAY_H,
                )
                parts.append(bub)
                idx += 1

    return s3d.assembly('popit_hexagon_tray', *parts)
