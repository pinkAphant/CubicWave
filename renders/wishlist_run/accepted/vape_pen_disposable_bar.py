"""Rounded-rectangle disposable bar vape with grip sleeve, LED, and duckbill mouthpiece."""
import sand3d as s3d

WIDTH = 24
DEPTH = 14
HEIGHT = 108

PINK = ("plastic", "#ff4e8a")
GRIP = ("rubber", "#22252a")
LED = ("light", "#48e8ff")


def build():
    parts = []
    # Matte rubber lower grip sleeve seated at z=0
    grip = s3d.at(s3d.material(s3d.box("lower_grip_sleeve", WIDTH, DEPTH, 36), *GRIP), z=0)
    parts.append(grip)

    # Pink plastic bar body (z=36..92)
    body = s3d.at(s3d.material(s3d.box("bar_vape_body", WIDTH, DEPTH, 56), *PINK), z=36)
    parts.append(body)

    # Cyan bottom airflow LED strip on front face (-Y)
    led = s3d.at(s3d.material(s3d.box("airflow_led", 12, 10, 10), *LED), y=-2, z=12)
    parts.append(led)

    # Duckbill mouthpiece (z=92..108)
    mouthpiece = s3d.at(s3d.material(s3d.box("duckbill_mouthpiece", 16, 10, 16), *GRIP), z=92)
    parts.append(mouthpiece)

    return s3d.assembly("vape_pen_disposable_bar", *parts)
