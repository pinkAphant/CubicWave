"""Telescopic under-hoist transmission jack with foot pedal and tilting saddle."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Four-leg caster spider at z=0..120 (680x680)
    for i, (cx, cy) in enumerate([(-300, -300), (300, -300), (-300, 300), (300, 300)]):
        with s3d.facets(8):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"caster_wheel_{i}", 80, 40), *RUBBER), x=cx, y=cy, z=40, rx=90)
            parts.append(wheel)
    spider = s3d.at(s3d.material(s3d.box("caster_spider_hub", 680, 680, 40), *BLUE), z=80)
    parts.append(spider)

    # Foot-pedal hydraulic pump & lower column (z=120..680)
    pump = s3d.at(s3d.material(s3d.box("hydraulic_pump_body", 220, 220, 180), *BLUE), z=120)
    pedal = s3d.at(s3d.material(s3d.box("foot_pedal", 140, 180, 24), *STEEL), y=-180, z=140)
    lower_col = s3d.at(s3d.material(s3d.box("lower_column", 110, 110, 420), *BLUE), z=300)
    parts.extend([pump, pedal, lower_col])

    # Telescopic upper column (z=680..1200)
    upper_col = s3d.at(s3d.material(s3d.box("upper_column", 76, 76, 520), *STEEL), z=680)
    parts.append(upper_col)

    # Tilting steel saddle tray on prismatic joint `cradle_raise` (z=1200..1280)
    saddle_base = s3d.at(s3d.material(s3d.box("saddle_tray_base", 320, 320, 24), *STEEL), z=1200)
    saddle_l = s3d.at(s3d.material(s3d.box("saddle_lip_l", 24, 320, 56), *STEEL), x=-148, z=1224)
    saddle_r = s3d.at(s3d.material(s3d.box("saddle_lip_r", 24, 320, 56), *STEEL), x=148, z=1224)
    saddle_group = s3d.group("transmission_saddle", saddle_base, saddle_l, saddle_r)
    s3d.joint("cradle_raise", saddle_group, on=s3d.bbox(upper_col, "+Z"), kind="prismatic", axis="Z", range=(0, 220))
    parts.append(saddle_group)

    return s3d.assembly("shop_high_transmission_jack", *parts)
