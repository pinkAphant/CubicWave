"""Ergonomic painted_metal pod stick with angled mouthpiece, airflow slider, and USB bezel."""
import sand3d as s3d

BATTERY = ("painted_metal", "#8C3248")
POD = ("plastic", "#202226")
CHROME = ("chrome", "#B4BCC4")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_stick_body", 18, 88), *BATTERY), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_cartridge", 16, 22), *POD), z=88))
        parts.append(s3d.at(s3d.material(s3d.cone("angled_mouthpiece", 14, 12, d2=10), *POD), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("airflow_slider", 10, 4, 10), *CHROME), y=-9, z=72))
    parts.append(s3d.at(s3d.material(s3d.box("usb_port_bezel", 10, 4, 6), *CHROME), x=8, z=12))
    return s3d.assembly("vape_pen_angled_drip", *parts)
