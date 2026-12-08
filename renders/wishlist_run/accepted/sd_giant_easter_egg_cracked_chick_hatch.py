"""Giant hatched Easter egg with a peeking chick seated at z=0."""
import sand3d as s3d

WIDTH = 620
DEPTH = 620
HEIGHT = 760

SHELL = ("ceramic", "#F6F2EA")
CHICK = ("fabric", "#FFE048")
BEAK = ("plastic", "#F27A24")
EYE = ("plastic", "#1E2025")


def build():
    parts = []
    with s3d.facets(12):
        # Lower eggshell cup (z=0..340) hollowed at the top
        outer_shell = s3d.at(
            s3d.material(s3d.sphere("lower_eggshell", 620), *SHELL),
            z=0,
        )
        inner_cut = s3d.at(
            s3d.sphere("inner_shell_cut", 540),
            z=60,
        )
        top_cut = s3d.at(
            s3d.box("top_shell_cut", 700, 700, 400),
            z=340,
        )
        lower_shell = s3d.cut(outer_shell, inner_cut, top_cut)
        parts.append(lower_shell)

        # Plump yellow chick peeking out of the cracked shell (z=220..620)
        chick_body = s3d.at(
            s3d.material(s3d.sphere("chick_body", 340), *CHICK),
            z=220,
        )
        chick_head = s3d.at(
            s3d.material(s3d.sphere("chick_head", 240), *CHICK),
            z=520,
        )
        parts.extend([chick_body, chick_head])

        # Orange beak and eyes
        beak = s3d.at(
            s3d.material(s3d.cone("chick_beak", 56, 64, d2=12), *BEAK),
            y=-110,
            z=620,
            rx=90,
        )
        eye_l = s3d.at(
            s3d.material(s3d.box("chick_eye_l", 24, 24, 24), *EYE),
            x=-48,
            y=-104,
            z=650,
        )
        eye_r = s3d.at(
            s3d.material(s3d.box("chick_eye_r", 24, 24, 24), *EYE),
            x=48,
            y=-104,
            z=650,
        )
        parts.extend([beak, eye_l, eye_r])

        # Two broken shell halves resting on the ground beside the egg
        for side, sx in [("left", -240), ("right", 240)]:
            shard = s3d.at(
                s3d.material(s3d.wedge(f"broken_shell_{side}", 140, 140, 120, top=20), *SHELL),
                x=sx,
                y=-40,
                z=0,
                rz=25 if side == "left" else -25,
            )
            parts.append(shard)

    return s3d.assembly("sd_giant_easter_egg_cracked_chick_hatch", *parts)
