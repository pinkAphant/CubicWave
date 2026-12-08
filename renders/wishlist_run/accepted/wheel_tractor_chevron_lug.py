"""Giant agricultural tractor tire with deep V-chevron tread lugs on a dished steel wheel."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
STEEL = ("painted_metal", "#D89A24")
HUB = ("painted_metal", "#2A2E34")


def build():
    with s3d.facets(14):
        # Hollowed rubber tire carcass (OD 1240, ID 680, width 420)
        tire_outer = s3d.at(s3d.cylinder("tire_carcass", 1240, 420), z=620, rx=90)
        tire_hole = s3d.at(s3d.cylinder("tire_bore", 680, 460), z=620, rx=90)
        tire = s3d.material(s3d.cut(tire_outer, tire_hole), *RUBBER)

        # Deep V-chevron tread lugs across tread band (max Y = 620)
        lugs = []
        for i in range(12):
            ang = i * 30
            # Left & right chevron halves of the V-lug
            for side, sx in (("l", -1), ("r", 1)):
                lug = s3d.box(f"chevron_lug_{i}_{side}", 110, 24, 140)
                lug = s3d.at(lug, x=sx * 55, y=-608, z=620, rz=sx * 24)
                lug = s3d.at(lug, ry=ang)
                lugs.append(s3d.material(lug, *RUBBER))

        # Heavy dished steel wheel rim (OD 680, width 380)
        rim_outer = s3d.at(s3d.cylinder("steel_rim", 680, 380), z=620, rx=90)
        rim_inner = s3d.at(s3d.cylinder("steel_rim_bore", 560, 400), z=620, rx=90)
        rim = s3d.material(s3d.cut(rim_outer, rim_inner), *STEEL)

        # Dished center hub cone + 8 heavy lug bolts
        hub_cone = s3d.at(s3d.cone("hub_cone", 420, 120, d2=220), y=-190, z=620, rx=90)
        hub_cap = s3d.at(s3d.cylinder("hub_cap", 220, 40), y=-310, z=620, rx=90)
        hub = s3d.material(s3d.join(hub_cone, hub_cap), *HUB)

        bolts = []
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            bx = int(round(160 * math.cos(ang)))
            bz = 620 + int(round(160 * math.sin(ang)))
            bolt = s3d.at(s3d.cylinder(f"lug_bolt_{i}", 36, 30), x=bx, y=-190, z=bz, rx=90)
            bolts.append(s3d.material(bolt, *HUB))

    return s3d.assembly(
        "wheel_tractor_chevron_lug",
        tire,
        *lugs,
        rim,
        hub,
        *bolts,
    )
