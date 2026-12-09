"""1959 tailfin land-yacht coupe seated at z=0."""
import sand3d as s3d

BODY = ("painted_metal", "#D84878")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#D8EEF4")
TIRE = ("rubber", "#1E2024")
RED = ("light", "#FF3C38")


def build():
    parts = []
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-920, -1420), (920, -1420), (-920, 1420), (920, 1420))):
            wh = s3d.at(s3d.cylinder("wheel_%d" % i, 640, 220), x=wx - 110, y=wy, z=320, ry=90)
            parts.append(s3d.material(wh, *TIRE))
            hub = s3d.at(s3d.cylinder("hub_%d" % i, 360, 240), x=wx - 120, y=wy, z=320, ry=90)
            parts.append(s3d.material(hub, *CHROME))
    body = s3d.at(s3d.chamfer(s3d.box("land_yacht_body", 1920, 5200, 620), 90), z=280)
    parts.append(s3d.material(body, *BODY))
    # wraparound greenhouse
    cab = s3d.at(s3d.chamfer(s3d.box("greenhouse", 1720, 2400, 520), 80), y=200, z=900)
    parts.append(s3d.material(cab, *GLASS))
    roof = s3d.at(s3d.chamfer(s3d.box("roof", 1760, 2500, 60), 20), y=200, z=1360)
    parts.append(s3d.material(roof, *BODY))
    # towering twin rear tailfins
    for i, sx in enumerate((-1, 1)):
        fin = s3d.at(s3d.chamfer(s3d.box("tailfin_%d" % i, 90, 900, 420), 30), x=sx * 915, y=2050, z=900)
        parts.append(s3d.material(fin, *BODY))
        lamp = s3d.at(s3d.box("taillight_%d" % i, 120, 300, 160), x=sx * 900, y=2350, z=620)
        parts.append(s3d.material(lamp, *RED))
    # wide Dagmar bumpers
    for i, sy in enumerate((-1, 1)):
        bumper = s3d.at(s3d.cylinder("dagmar_bumper_%d" % i, 120, 2040), x=-1020, y=sy * 2640, z=420, ry=90)
        parts.append(s3d.material(bumper, *CHROME))
    return s3d.assembly("roadtrip_chrome_fin_cadillac", *parts)
