"""Moving-head laser projector with dual-arm yoke and 140 mm collimating lens."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1D2024")
HEAD_PLASTIC = ("plastic", "#2C3036")
BEAM_LIGHT = ("light", "#D8F0FF")

WIDTH = 480
DEPTH = 480
HEIGHT = 740


def build():
    parts = []
    # Base plinth seated at z=0
    base = s3d.chamfer(s3d.material(s3d.box("laser_base_plinth", 480, 480, 60), *DARK_METAL), 8)
    parts.append(base)

    # Dual-arm yoke holding rotating barrel head
    with s3d.facets(12):
        for side, sx in [("left", -180), ("right", 180)]:
            arm = s3d.at(
                s3d.material(s3d.box(f"yoke_arm_{side}", 44, 120, 320), *DARK_METAL),
                x=sx,
                z=60,
            )
            parts.append(arm)

        # Rotating barrel head (z=380..580)
        head = s3d.at(
            s3d.material(s3d.cylinder("rotating_barrel_head", 220, 200), *HEAD_PLASTIC),
            z=380,
        )
        # 140 mm collimating lens on top (z=580..600)
        lens = s3d.at(
            s3d.material(s3d.cylinder("collimating_lens", 140, 20), *BEAM_LIGHT),
            z=580,
        )
        # Vertical beam emitter column rising to z=740
        beam_col = s3d.at(
            s3d.material(s3d.cylinder("beam_emitter_column", 64, 140), *BEAM_LIGHT),
            z=600,
        )
        parts.extend([head, lens, beam_col])

    return s3d.assembly("ev_laser_fx_moving_head_beam", *parts)
