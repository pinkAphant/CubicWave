"""Ergonomic C-curved walnut and steel box mod seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4C34")
STEEL = ("steel", "#3C4147")
CHROME = ("chrome", "#BCC4CC")
GLASS = ("glass", "#D4EEF4")


def build():
    parts = []
    # Main ergonomic C-curved walnut body (24 x 54 x 112 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_walnut_body", 24, 54, 112), *WALNUT), z=0))
    # Contoured palm back steel spine (z=12..104)
    parts.append(s3d.at(s3d.material(s3d.box("mod_palm_spine", 14, 22, 92), *STEEL), x=12, z=12))
    # Chrome trigger button
    parts.append(s3d.at(s3d.material(s3d.box("mod_chrome_trigger", 10, 16, 18), *CHROME), x=-12, z=76))
    # Glass RTA tank on top (z=112..134)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mod_rta_tank", 22, 22), *GLASS), z=112))
    return s3d.assembly("box_mod_curved_grip", *parts)
