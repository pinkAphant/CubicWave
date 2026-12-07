"""Round pub high-top drinking table with cast base, brass footrest, and walnut top."""
import sand3d as s3d

STEEL = ("steel", "#26292E")
BRASS = ("brass", "#D4A446")
WALNUT = ("walnut", "#5C3A22")


def build():
    parts = []
    # Heavy 4-foot cast dark-steel base at z=0..50
    for angle_rz in (0, 90):
        foot_bar = s3d.at(
            s3d.material(s3d.box(f"bistro_base_foot_{angle_rz}", 580, 64, 44), *STEEL),
            z=0,
            rz=angle_rz,
        )
        parts.append(foot_bar)

    # Central column (d=90, h=1000, facets(10)) at z=20..1020
    with s3d.facets(10):
        column = s3d.at(
            s3d.material(s3d.cylinder("bistro_central_column", 90, 1000), *STEEL),
            z=20,
        )
        parts.append(column)

    # Brass footrest torus at z=280 + 4 spoke struts connecting to column
    with s3d.facets(8):
        footrest = s3d.at(
            s3d.material(s3d.torus("bistro_brass_footrest", 420, 24), *BRASS),
            z=280,
        )
        parts.append(footrest)

    for angle_rz in (0, 90):
        spoke = s3d.at(
            s3d.material(s3d.box(f"bistro_footrest_spoke_{angle_rz}", 410, 18, 18), *BRASS),
            z=271,
            rz=angle_rz,
        )
        parts.append(spoke)

    # Thick round walnut tabletop (d=760, h=46, facets(16)) at z=1014..1060 with brass edge band
    with s3d.facets(16):
        tabletop = s3d.at(
            s3d.material(s3d.cylinder("bistro_walnut_top", 748, 46), *WALNUT),
            z=1014,
        )
        edge_band = s3d.at(
            s3d.material(s3d.tube("bistro_brass_edge_band", 760, 744, 34), *BRASS),
            z=1020,
        )
        parts.extend([tabletop, edge_band])

    return s3d.assembly("bar_hightop_bistro_table", *parts)
