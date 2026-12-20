"""Oval chrome tray holding a fluted glass sugar pourer and ceramic creamer."""
import sand3d as s3d

CHROME = ("chrome", "#c0c8d0")
GLASS = ("glass", "#d8eef4")
CERAMIC = ("ceramic", "#f0ece2")


def build():
    parts = []
    with s3d.facets(12):
        tray = s3d.extrude("chrome_tray", s3d.ellipse(190, 110), 10)
        parts.append(s3d.at(s3d.material(tray, *CHROME), z=0))
        sugar = s3d.at(s3d.material(s3d.cone("fluted_sugar_pourer", 56, 110, d2=42), *GLASS), x=-45, z=10)
        creamer = s3d.at(s3d.material(s3d.cone("ceramic_creamer", 58, 82, d2=42), *CERAMIC), x=45, z=10)
        parts.extend([sugar, creamer])
        handle = s3d.wire("creamer_handle", [(72, 0, 70), (95, 0, 70), (95, 0, 25), (72, 0, 25)], 10)
        parts.append(s3d.material(handle, *CERAMIC))
    return s3d.assembly("caddy_sugar_creamer_set", *parts)
