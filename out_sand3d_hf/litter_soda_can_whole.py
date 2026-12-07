"""Upright intact red painted_metal/aluminium 330ml soda can at z=0 (70x70x126mm), dynamic physics prop (PIECE_META dynamic_root=True, dynamic mass 0.2 kg).

Facets: painted_metal body (d=70, z=0..112), tapered brushed aluminium top neck (z=112..126) with recessed top end pocket and chunky pull-tab bar. No cavities.
"""
import sand3d as s3d

PAINT = ("painted_metal", "#b81d24")
ALUMINIUM = ("aluminium", "#cfd2d8")

PIECE_META = {"dynamic_root": True, "root_node": "body", "mass_kg": {"body": 0.2}, "root_extras": {"propRole": "soda_can_whole", "socketType": "prop", "contactDots": []}}


def build():
    body = s3d.material(s3d.at(s3d.extrude("body", s3d.polygon(10, 70), 112), z=0), *PAINT)
    neck = s3d.material(s3d.at(s3d.extrude("neck", s3d.polygon(10, 56), 14), z=112), *ALUMINIUM)
    pull_tab = s3d.material(
        s3d.at(s3d.extrude("pull_tab", s3d.polygon(10, 44), 12), z=124), *ALUMINIUM
    )
    return s3d.assembly("litter_soda_can_whole", body, neck, pull_tab)
