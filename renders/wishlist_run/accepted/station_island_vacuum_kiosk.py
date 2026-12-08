"""Coin-operated car vacuum station with drum, motor cap, coin box, and hose."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C4CCD2")
RED = ("painted_metal", "#C82824")
CONCRETE = ("concrete", "#9A9A92")
RUBBER = ("rubber", "#222428")


def build():
    pad = s3d.at(s3d.material(s3d.box("concrete_pad", 620, 620, 40), *CONCRETE), z=0)
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("vacuum_drum", 480, 920), *STEEL), z=40)
        cap = s3d.at(s3d.material(s3d.dome("motor_cap", 480, 220), *RED), z=960)
    coinbox = s3d.at(s3d.material(s3d.box("coin_box", 180, 120, 220), *RED), y=-270, z=620)
    with s3d.facets(8):
        hose = s3d.wire("looped_hose", [
            (220, 0, 760), (300, 0, 760), (300, 0, 320),
            (120, 0, 220), (60, 0, 420), (60, 0, 620)
        ], 48)
    hose = s3d.material(hose, *RUBBER)
    return s3d.assembly("station_island_vacuum_kiosk", pad, drum, cap, coinbox, hose)
