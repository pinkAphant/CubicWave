"""20-ton hydraulic bottle jack seated at z=0 (160x180x320 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#2e5896")
CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("base_flange", 160, 24), *BLUE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cylinder_body", 110, 190), *BLUE), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ram_screw", 44, 110), *CHROME), z=214))
        parts.append(s3d.at(s3d.material(s3d.cylinder("saddle_cap", 90, 16), *BLUE), z=304))
    parts.append(s3d.at(s3d.material(s3d.box("pump_socket", 34, 34, 60), *BLUE), x=63, z=60))
    ram = s3d.at(s3d.material(s3d.cylinder("ram_extend", 44, 110), *CHROME), z=214)
    s3d.joint("ram_extend", ram, on=s3d.bbox(parts[2], "+Z"), kind="prismatic", axis="Z", range=(0, 60))
    parts.append(ram)
    return s3d.assembly("shop_heavy_bottle_jack", *parts)
