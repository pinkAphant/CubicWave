"""Festive pair of striped acoustic maracas resting side by side at z=0."""
import sand3d as s3d

BIRCH = ("birch", "#D8B584")
CRIMSON = ("glossy_plastic", "#D6392E")
YELLOW = ("glossy_plastic", "#F0C438")
TEAL = ("glossy_plastic", "#2E8F8E")
ORANGE = ("glossy_plastic", "#EB7A28")


def _make_maraca(prefix, color_a, color_b, x_start, y_pos, band_a, band_b, tip_end):
    parts = []
    with s3d.facets(8):
        handle = s3d.at(
            s3d.material(
                s3d.revolve(
                    f"{prefix}_handle",
                    s3d.poly([(0, 0), (14, 0), (11, 56), (14, 108), (0, 108)]),
                ),
                *BIRCH,
            ),
            x=x_start,
            y=y_pos,
            z=46,
            ry=90,
        )
        gourd_base = s3d.at(
            s3d.material(
                s3d.revolve(
                    f"{prefix}_gourd_base",
                    s3d.poly([(0, 108), (18, 108), (46, band_a), (0, band_a)]),
                ),
                *color_a,
            ),
            x=x_start,
            y=y_pos,
            z=46,
            ry=90,
        )
        gourd_band = s3d.at(
            s3d.material(
                s3d.revolve(
                    f"{prefix}_gourd_band",
                    s3d.poly([(0, band_a), (46, band_a), (46, band_b), (0, band_b)]),
                ),
                *color_b,
            ),
            x=x_start,
            y=y_pos,
            z=46,
            ry=90,
        )
        gourd_tip = s3d.at(
            s3d.material(
                s3d.revolve(
                    f"{prefix}_gourd_tip",
                    s3d.poly([(0, band_b), (46, band_b), (16, tip_end - 4), (0, tip_end)]),
                ),
                *color_a,
            ),
            x=x_start,
            y=y_pos,
            z=46,
            ry=90,
        )
        parts.extend([handle, gourd_base, gourd_band, gourd_tip])
    return parts


def build():
    parts = []
    parts.extend(_make_maraca("m1", CRIMSON, YELLOW, -110, -39, 160, 182, 220))
    parts.extend(_make_maraca("m2", TEAL, ORANGE, -106, 39, 152, 174, 214))
    return s3d.assembly("inst_maracas_pair", *parts)
