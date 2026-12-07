"""Sprawled belly-down sleepy polar bear plushie with paws, head, snout, and scarf."""
import sand3d as s3d

WHITE_FUR = ("velvet", "#F3F5F7")
NOSE_DARK = ("plastic", "#22252A")
SCARF_ICE = ("fabric", "#9BC4E2")

W, D, H = 210, 360, 160


def build():
    parts = []
    # Elongated snow-white velvet loaf torso resting flat at z=0 (180 x 210 x 110)
    with s3d.facets(10):
        torso = s3d.at(
            s3d.material(s3d.cylinder("bear_loaf_torso", 150, 210), *WHITE_FUR),
            x=0, y=130, z=75, rx=90,
        )
        # Resting chin-down oval head at front (-Y)
        head = s3d.at(
            s3d.material(s3d.sphere("bear_oval_head", 124), *WHITE_FUR),
            x=0, y=-100, z=26,
        )
        # Snout + dark charcoal button nose
        snout = s3d.at(
            s3d.material(s3d.cylinder("bear_snout", 54, 42), *WHITE_FUR),
            x=0, y=-130, z=48, rx=90,
        )
        nose = s3d.at(
            s3d.material(s3d.cylinder("bear_button_nose", 22, 16), *NOSE_DARK),
            x=0, y=-164, z=56, rx=90,
        )
        parts.extend([torso, head, snout, nose])

    # Tiny round top ears (x=±42, z=130..160) & stubby tail at rear
    with s3d.facets(8):
        for side, ex in (("left", -44), ("right", 44)):
            ear = s3d.at(
                s3d.material(s3d.cylinder(f"bear_ear_{side}", 36, 18), *WHITE_FUR),
                x=ex, y=-76, z=142, rx=90,
            )
            parts.append(ear)
        tail = s3d.at(
            s3d.material(s3d.cylinder("bear_tail_puff", 38, 28), *WHITE_FUR),
            x=0, y=156, z=72, rx=90,
        )
        parts.append(tail)

    # Four stubby paws splayed flat forward and back at z=0..42 (width 210, length 360)
    for idx, (px, py, pw) in enumerate(((-68, -130, 74), (68, -130, 74), (-78, 138, 54), (78, 138, 54))):
        paw = s3d.at(
            s3d.material(s3d.box(f"bear_paw_{idx+1}", pw, 92, 42), *WHITE_FUR),
            x=px, y=py, z=0,
        )
        parts.append(paw)

    # Pale-ice fabric knit neck scarf wrapped between torso and head
    with s3d.facets(10):
        scarf_ring = s3d.at(
            s3d.material(s3d.cylinder("knit_neck_scarf", 136, 36), *SCARF_ICE),
            x=0, y=-34, z=68, rx=90,
        )
        parts.append(scarf_ring)
    scarf_tail = s3d.at(
        s3d.material(s3d.box("scarf_tail_flap", 36, 64, 18), *SCARF_ICE),
        x=-58, y=-74, z=12, rz=24,
    )
    parts.append(scarf_tail)

    return s3d.assembly("plush_bear_polar_sleepy", *parts)
