"""shop_high_transmission_jack — 680x680x1280 mm telescopic under-hoist transmission jack seated at z=0.

Four-leg `painted_metal` (#2e5896) caster spider, foot-pedal hydraulic pump, and a tilting
`steel` (#383c42) saddle tray on a telescopic mast (`cradle_raise`, 0..420 mm).
"""
import sand3d as s3d

BLUE = ("painted_metal", "#2e5896")
STEEL = ("steel", "#383c42")
RUBBER = ("rubber", "#1d1f22")

WHEEL_D = 90
SPIDER_Z = 90


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, y) in enumerate(((290, 0), (-290, 0), (0, 290), (0, -290))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_wheel_{i}", WHEEL_D, 40), *RUBBER),
                                x=x, y=y, z=WHEEL_D // 2, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("caster_spider", 620, 620, 40), *BLUE), z=SPIDER_Z))

    # foot-pedal hydraulic pump on the spider
    parts.append(s3d.at(s3d.material(s3d.box("pump_body", 160, 220, 120), *BLUE), y=-120, z=SPIDER_Z + 40))
    parts.append(s3d.at(s3d.material(s3d.box("foot_pedal", 140, 120, 24), *STEEL), y=-260, z=SPIDER_Z + 40))

    # telescopic mast: outer sleeve + inner column
    parts.append(s3d.at(s3d.material(s3d.box("mast_outer", 140, 140, 560), *BLUE), z=SPIDER_Z + 40))
    inner = s3d.at(s3d.material(s3d.box("mast_inner", 100, 100, 560), *STEEL), z=SPIDER_Z + 40)
    tray = s3d.at(s3d.material(s3d.box("saddle_tray", 420, 420, 30), *STEEL), z=SPIDER_Z + 40 + 560)
    lip_f = s3d.at(s3d.material(s3d.box("tray_lip_f", 420, 24, 60), *STEEL), y=200, z=SPIDER_Z + 40 + 590)
    lip_b = s3d.at(s3d.material(s3d.box("tray_lip_b", 420, 24, 60), *STEEL), y=-200, z=SPIDER_Z + 40 + 590)
    cradle = s3d.group("cradle_group", inner, tray, lip_f, lip_b)
    s3d.joint("cradle_raise", cradle, on=s3d.bbox(parts[5], "+Z"), kind="prismatic", axis="Z", range=(0, 420))
    parts.append(cradle)

    return s3d.assembly("shop_high_transmission_jack", *parts)
