"""C-arched leaping koi fountain with hollow scalloped basin and water spout."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1800, 1800, 2150
MARBLE = ("marble", "#E8E1D3")
SHADE = ("marble", "#C5C3B9")
ROCK = ("rock", "#66716E")
BRASS = ("brass", "#D5A743")
WATER = ("water", "#55B8D2")


def build():
    with s3d.facets(8):
        foot = s3d.at(s3d.cylinder("octagonal_basin_foot", 1640, 150), z=0)
        bowl = s3d.at(s3d.cylinder("scalloped_marble_catch_basin", WIDTH, 430), z=150)
        basin = s3d.shell(bowl, 85, open="+Z")
        water = s3d.at(s3d.cylinder("clear_blue_water_disc", 1600, 35), z=455)
        mound = s3d.loft("central_faceted_rock_mound",
                         s3d.at(s3d.polygon(7, 560), z=480),
                         s3d.at(s3d.polygon(6, 390), x=50, z=690),
                         s3d.at(s3d.polygon(5, 220), x=100, z=850))
        body = s3d.loft("c_arched_leaping_koi_body",
                        s3d.at(s3d.ellipse(180, 230), x=120, y=80, z=740),
                        s3d.at(s3d.ellipse(330, 290), x=300, y=40, z=1020),
                        s3d.at(s3d.ellipse(390, 320), x=270, y=-10, z=1350),
                        s3d.at(s3d.ellipse(320, 280), x=40, y=-30, z=1650),
                        s3d.at(s3d.ellipse(240, 230), x=-230, y=-70, z=1770))
        head = s3d.at(s3d.sphere("open_mouthed_koi_head", 350), x=-270, y=-90, z=1660)
        mouth_cut = s3d.at(s3d.cylinder("open_mouth_cutter", 130, 180), x=-390, y=-150, z=1760, ry=65)
        head = s3d.cut(head, mouth_cut)
        lip = s3d.at(s3d.torus("gilded_open_mouth_lip", 130, 28), x=-410, y=-155, z=1830, ry=65)
        tail_a = s3d.at(s3d.wedge("split_caudal_fan_left", 350, 85, 350), x=40, y=80, z=500, ry=-48, rz=-18)
        tail_b = s3d.transform(s3d.copy(tail_a), mirror="y")
        dorsal = s3d.at(s3d.wedge("high_swept_dorsal_fin", 95, 340, 520), x=380, y=70, z=1190, ry=22)
        fin_l = s3d.at(s3d.wedge("swept_pectoral_fin_l", 360, 80, 350), x=0, y=-80, z=1430, ry=-55, rz=-20)
        fin_r = s3d.transform(s3d.copy(fin_l), mirror="y")
        crown = s3d.at(s3d.cone("gilded_dorsal_crown", 150, 220, d2=20), x=-180, z=1800)
        spout = s3d.wire("arching_translucent_water_spout",
                         [(-455, -160, 1860), (-600, -120, 2098), (-790, -40, 1940), (-850, 20, 1550), (-720, 80, 490)], 72)
        splash = s3d.at(s3d.torus("spout_splash_ring", 280, 45), x=-720, y=80, z=500)
        eye = s3d.at(s3d.sphere("gilded_koi_eye", 65), x=-330, y=-250, z=1790)
    parts = [s3d.material(foot, *SHADE), s3d.material(basin, *MARBLE), s3d.material(water, *WATER),
             s3d.material(mound, *ROCK), s3d.material(body, *MARBLE), s3d.material(head, *MARBLE),
             s3d.material(lip, *BRASS), s3d.material(tail_a, *MARBLE), s3d.material(tail_b, *MARBLE),
             s3d.material(dorsal, *BRASS), s3d.material(fin_l, *MARBLE), s3d.material(fin_r, *MARBLE),
             s3d.material(crown, *BRASS), s3d.material(spout, *WATER), s3d.material(splash, *WATER), s3d.material(eye, *BRASS)]
    for i in range(8):
        import math
        a = math.radians(i*45)
        rib = s3d.at(s3d.box(f"scalloped_basin_rib_{i}", 90, 120, 300), x=int(835*math.sin(a)), y=int(-835*math.cos(a)), z=220, rz=i*45)
        parts.append(s3d.material(rib, *SHADE))
    return s3d.assembly("statue_koi_fountain_leap", *parts)
