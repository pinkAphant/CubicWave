"""Wall-projecting winged bronze gargoyle with open rain drain (620x1240x740 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 620, 1240, 740
PLATE_W, PLATE_D, PLATE_H = 520, 120, 620
CONCRETE = ("concrete", "#74746E")
COPPER = ("copper", "#426B60")
BRASS = ("brass", "#B18B47")


def build():
    plate = s3d.chamfer(s3d.at(s3d.box("flanged_wall_mounting_plate", PLATE_W, PLATE_D, PLATE_H), y=60, z=0), 25)
    flange = s3d.chamfer(s3d.at(s3d.box("projecting_support_flange", 360, 240, 260), y=200, z=150), 30)
    parts = [s3d.material(plate, *CONCRETE), s3d.material(flange, *CONCRETE)]
    with s3d.facets(8):
        body = s3d.at(s3d.cone("leaping_grotesque_body", 350, 650, d2=240), y=825, z=250, rx=90)
        shoulders = s3d.chamfer(s3d.at(s3d.box("gargoyle_shoulders", 480, 270, 280), y=740, z=240), 45)
        head = s3d.chamfer(s3d.at(s3d.box("grotesque_drain_head", 360, 300, 300), y=955, z=230), 45)
        mouth = s3d.at(s3d.tube("open_tubular_drain_mouth", 270, 160, 250), y=1240, z=245, rx=90)
        lip = s3d.at(s3d.torus("brass_drain_lip", 215, 35), y=1220, z=380, rx=90)
        horn_l = s3d.at(s3d.cone("swept_gargoyle_horn_l", 100, 280, d2=15), x=-130, y=900, z=506, rx=-35)
        horn_r = s3d.at(s3d.cone("swept_gargoyle_horn_r", 100, 280, d2=15), x=130, y=900, z=506, rx=-35)
        claw_l = s3d.wire("tucked_front_claw_l", [(-190, 760, 280), (-230, 920, 170), (-160, 1050, 130)], 60)
        claw_r = s3d.wire("tucked_front_claw_r", [(190, 760, 280), (230, 920, 170), (160, 1050, 130)], 60)
        rear_l = s3d.wire("tucked_rear_claw_l", [(-120, 390, 260), (-210, 530, 130), (-170, 650, 90)], 65)
        rear_r = s3d.wire("tucked_rear_claw_r", [(120, 390, 260), (210, 530, 130), (170, 650, 90)], 65)
        tail = s3d.wire("curled_gargoyle_tail", [(0, 280, 360), (0, 190, 580), (0, 400, 650), (0, 520, 580)], 55)
    parts += [s3d.material(p, *COPPER) for p in
              (body, shoulders, head, mouth, horn_l, horn_r, claw_l, claw_r, rear_l, rear_r, tail)]
    parts.append(s3d.material(lip, *BRASS))
    wing_profile = [(90, 690), (290, 500), (310, 250), (190, 400), (75, 250), (60, 550)]
    wing_r = s3d.at(s3d.extrude("swept_back_bat_wing_r", s3d.poly(wing_profile), 60), z=400)
    wing_l = s3d.transform(s3d.copy(wing_r), mirror="x")
    rib_r = s3d.wire("raised_wing_rib_r", [(120, 640, 420), (190, 500, 450), (220, 280, 440)], 40)
    rib_l = s3d.transform(s3d.copy(rib_r), mirror="x")
    parts += [s3d.material(wing_r, *COPPER), s3d.material(wing_l, *COPPER),
              s3d.material(rib_r, *BRASS), s3d.material(rib_l, *BRASS)]
    return s3d.assembly("statue_bronze_gargoyle_spout", *parts)
