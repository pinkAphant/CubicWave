"""Cobalt lavender pillow-mist spray bottle with chrome pump and clear cap."""
import sand3d as s3d

COBALT = ("glass", "#284A8C")
CHROME = ("chrome", "#D6DCE2")
CLEAR = ("glass", "#E6F0F5")


def build():
    with s3d.facets(18):
        body = s3d.at(s3d.material(s3d.cylinder("cobalt_mist_body", 46, 92), *COBALT), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("chrome_pump_collar", 26, 14), *CHROME), z=92)
        nozzle = s3d.at(s3d.material(s3d.cylinder("chrome_pump_nozzle", 14, 18), *CHROME), z=106)
        cap = s3d.at(s3d.material(s3d.cylinder("clear_safety_cap", 46, 18), *CLEAR), z=124)
    return s3d.assembly("pillow_mist_spray", body, collar, nozzle, cap)
