"""26-string Celtic lever harp with walnut soundbox, curved neck, brass pins, and chrome strings."""
import sand3d as s3d

WALNUT = ("walnut", "#6E3820")
BRASS = ("brass", "#D9AC3C")
CHROME = ("chrome", "#DCE2E8")

WIDTH = 680
DEPTH = 340
HEIGHT = 1180


def build():
    parts = []
    # Tapered walnut soundbox seated at z=0
    box_outer = s3d.at(
        s3d.material(s3d.box("soundbox_outer", 180, DEPTH, 620), *WALNUT),
        x=-230,
        z=0,
    )
    box_cav = s3d.at(
        s3d.box("soundbox_cavity", 140, DEPTH - 40, 580),
        x=-230,
        z=20,
    )
    soundbox = s3d.cut(box_outer, box_cav)
    parts.append(soundbox)

    # Carved walnut pillar on the right
    pillar = s3d.at(
        s3d.material(s3d.box("carved_pillar", 90, 110, 1040), *WALNUT),
        x=295,
        z=0,
    )
    parts.append(pillar)

    # Curved harmonic neck connecting pillar to soundbox top
    neck = s3d.at(
        s3d.material(s3d.box("harmonic_neck", 520, 90, 80), *WALNUT),
        x=40,
        z=1020,
        ry=-14,
    )
    parts.append(neck)

    # Brass tuning pins along the neck
    with s3d.facets(6):
        for i in range(8):
            px = -180 + i * 60
            pz = 1040 + i * 14
            pin = s3d.at(
                s3d.material(s3d.cylinder(f"brass_pin_{i}", 16, 40), *BRASS),
                x=px,
                y=-45,
                z=pz,
                rx=90,
            )
            parts.append(pin)

    # Chrome string array (26 strings represented by 10 distinct chords)
    for i in range(10):
        sx = -180 + i * 44
        str_len = 980 - i * 20
        string = s3d.at(
            s3d.material(s3d.box(f"chrome_string_{i}", 10, 10, str_len), *CHROME),
            x=sx,
            y=-20,
            z=60,
        )
        parts.append(string)

    return s3d.assembly("hobby_harp_celtic_lever", *parts)
