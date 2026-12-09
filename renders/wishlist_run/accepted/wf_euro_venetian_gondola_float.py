"""Sleek black carnival gondola float with chrome ferro prow and crimson cabin."""
import sand3d as s3d

BLACK = ("painted_metal", "#1B1D22")
CHROME = ("chrome", "#D8DEE6")
CRIMSON = ("velvet", "#9E1B30")
BRASS = ("brass", "#D6AA44")


def build():
    parts = []
    # 4 small black wheels at z=0..220
    with s3d.facets(8):
        for wx in (-1050, 1050):
            for wy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 220, 60), *BLACK), x=wx, y=wy - 30, z=110, rx=90))

    # Sleek black curved hull (3000 x 1100 x 420 at z=220..640)
    hull = s3d.at(s3d.material(s3d.box("gondola_hull", 3000, 1100, 420), *BLACK), z=220)
    parts.append(hull)

    # Chrome ferro prow rising at front (+X) to z=1650
    prow_base = s3d.at(s3d.material(s3d.box("ferro_prow_base", 120, 120, 600), *CHROME), x=1420, z=640)
    prow_blade = s3d.at(s3d.material(s3d.wedge("ferro_prow_blade", 160, 40, 410), *CHROME), x=1420, z=1240)
    parts.extend([prow_base, prow_blade])

    # Crimson velvet cabin at rear (-X)
    cabin = s3d.at(s3d.material(s3d.box("velvet_cabin", 1100, 920, 790), *CRIMSON), x=-750, z=640)
    parts.append(cabin)

    # Brass cabin roof trim
    roof_trim = s3d.at(s3d.material(s3d.box("cabin_roof_trim", 1140, 960, 40), *BRASS), x=-750, z=1430)
    parts.append(roof_trim)

    return s3d.assembly("wf_euro_venetian_gondola_float", *parts)
