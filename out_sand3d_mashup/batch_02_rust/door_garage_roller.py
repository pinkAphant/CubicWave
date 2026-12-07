"""Roll-up corrugated garage door with overhead drum box and side tracks 2100x300x2320 mm."""
import sand3d as s3d

SLAT = ("painted_metal", "#636E75")
FRAME = ("steel", "#3D4248")
DRUM = ("painted_metal", "#7C452C")
KEYPAD = ("plastic", "#22252A")
LED = ("light", "#34EB64")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 2100, 300, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 300, 2272), *FRAME), x=-995, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 300, 2272), *FRAME), x=995, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 2100, 300, 130), *FRAME), z=2190))
    parts.append(s3d.at(s3d.material(s3d.box("roller_housing", 2060, 360, 260), *DRUM), y=20, z=2060))
    for sz in range(60, 2020, 190):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{sz}", 1864, 36, 174), *SLAT), z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("pull_handle", 240, 44, 34), *FRAME), y=-34, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 110, 44, 155), *KEYPAD), x=995, y=-172, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 40, 12, 22), *LED), x=995, y=-194, z=1236))
    return s3d.assembly("door_garage_roller", *parts)
