"""Knurled aluminium travel earplug canister with open lid and foam plugs."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#4A88B8")
FOAM = ("foam", "#F2A838")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("canister_body", 28, 42), *ALUMINIUM), x=-12, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("earplug_left", 12, 22, d2=6), *FOAM), x=12, y=-8, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("earplug_right", 12, 22, d2=6), *FOAM), x=12, y=8, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("open_screw_lid", 28, 12), *ALUMINIUM), x=-12, z=42))
    return s3d.assembly("earplugs_travel_pod", *parts)
