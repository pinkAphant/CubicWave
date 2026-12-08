import sand3d as s3d

BLACK = ("painted_metal", "#1e2226")
CAKE = ("oak", "#4a2c1a")
FROST = ("plastic", "#f97316")


def tray(name, w, d, z):
    profile = s3d.poly([(-w/2, -d/2+30), (-w/2, d/2-45), (-w/2+35, d/2), (w/2-35, d/2), (w/2, d/2-45), (w/2, -d/2+30), (w/2-30, -d/2), (-w/2+30, -d/2)])
    return s3d.at(s3d.material(s3d.shell(s3d.extrude(name, profile, 18), 10, open="+Z"), *BLACK), z=z)


def build():
    parts = [s3d.at(s3d.material(s3d.box("gothic_spine_foot", 160, 140, 20), *BLACK), z=0),
             s3d.at(s3d.material(s3d.box("gothic_spine", 24, 24, 360), *BLACK), y=60, z=20)]
    for tier, (w, d, z) in enumerate([(280, 220, 30), (220, 175, 165), (160, 130, 285)]):
        parts.append(tray("coffin_tray_%d" % tier, w, d, z))
        for j, (x, y) in enumerate([(0, -15)]):
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder("cupcake_%d_%d" % (tier, j), 45, 28), *CAKE), x=x, y=y, z=z+10))
                parts.append(s3d.at(s3d.material(s3d.cone("frosting_%d_%d" % (tier, j), 50, 25, d2=10), *FROST), x=x, y=y, z=z+38))
    return s3d.assembly("hallow_treat_stand_3tier_coffin", *parts)
