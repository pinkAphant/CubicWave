"""Stylized low-poly trophy case with recessed uplight ring and championship bowl."""
import sand3d as s3d

WIDTH = 680
DEPTH = 680
HEIGHT = 1520

DARK_METAL = ("painted_metal", "#1c1e22")
UPLIGHT = ("light", "#ffe8a0")
CHROME = ("chrome", "#d8dee6")


def build():
    parts = []
    # Sleek painted_metal column base seated at z=0
    base = s3d.at(s3d.material(s3d.box("trophy_plinth_base", WIDTH, DEPTH, 120), *DARK_METAL), z=0)
    column = s3d.at(s3d.material(s3d.box("trophy_plinth_column", 420, 420, 920), *DARK_METAL), z=120)
    parts.extend([base, column])

    # Recessed light (#ffe8a0) uplight ring at z=1040..1060
    with s3d.facets(12):
        uplight_ring = s3d.at(
            s3d.material(s3d.cylinder("uplight_ring", 460, 20), *UPLIGHT),
            z=1040,
        )
        parts.append(uplight_ring)

    # Silver chrome championship bowl at z=1060..1520
    with s3d.facets(12):
        bowl_stem = s3d.at(
            s3d.material(s3d.cylinder("bowl_stem", 120, 180), *CHROME),
            z=1060,
        )
        bowl_foot = s3d.at(
            s3d.material(s3d.cylinder("bowl_foot", 240, 40), *CHROME),
            z=1240,
        )
        bowl = s3d.at(
            s3d.material(s3d.cone("championship_bowl", 160, 240, d2=420), *CHROME),
            z=1280,
        )
        parts.extend([bowl_stem, bowl_foot, bowl])

    return s3d.assembly("ev_trophy_case_spotlight_mvp_plinth", *parts)
