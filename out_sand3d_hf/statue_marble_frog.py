"""Plump faceted marble civic frog on a stepped plinth (920x1020x1180 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 920, 1020, 1180
PLINTH_H = 420
CONCRETE = ("concrete", "#85847E")
MARBLE = ("marble", "#E4E0D6")
MARBLE_SHADE = ("marble", "#C9C5BB")


def build():
    base = s3d.chamfer(s3d.at(s3d.box("frog_pedestal_base", WIDTH, DEPTH, 120), z=0), 20)
    step = s3d.chamfer(s3d.at(s3d.box("frog_pedestal_step", 840, 940, 220), z=120), 18)
    cap = s3d.chamfer(s3d.at(s3d.box("frog_pedestal_cap", WIDTH, DEPTH, 80), z=340), 14)
    with s3d.facets(8):
        torso = s3d.at(s3d.sphere("chunky_egg_torso", 620), y=80, z=450, rx=-10)
        jaw = s3d.chamfer(s3d.at(s3d.box("wide_wedge_frog_jaw", 570, 360, 190), y=-170, z=790), 55)
        smile_cut = s3d.at(s3d.box("carved_smile_crease_cutter", 430, 55, 28), y=-350, z=855)
        jaw = s3d.cut(jaw, smile_cut)
        brow = s3d.chamfer(s3d.at(s3d.box("frog_brow_bridge", 500, 300, 100), y=-100, z=960), 30)
        eye_l = s3d.at(s3d.dome("bulging_dome_eye_l", 210, 190), x=-175, y=-120, z=990)
        eye_r = s3d.at(s3d.dome("bulging_dome_eye_r", 210, 190), x=175, y=-120, z=990)
        haunch_l = s3d.at(s3d.wedge("folded_haunch_wedge_l", 300, 450, 390), x=-270, y=170, z=430, rz=0)
        haunch_r = s3d.at(s3d.wedge("folded_haunch_wedge_r", 300, 450, 390), x=270, y=170, z=430, rz=0)
        leg_l = s3d.at(s3d.cylinder("sturdy_front_leg_l", 130, 430), x=-175, y=-250, z=420, rx=-12)
        leg_r = s3d.at(s3d.cylinder("sturdy_front_leg_r", 130, 430), x=175, y=-250, z=420, rx=-12)
        foot_l = s3d.chamfer(s3d.at(s3d.box("front_frog_foot_l", 220, 300, 90), x=-175, y=-300, z=420), 25)
        foot_r = s3d.chamfer(s3d.at(s3d.box("front_frog_foot_r", 220, 300, 90), x=175, y=-300, z=420), 25)
    return s3d.assembly("statue_marble_frog",
                        s3d.material(base, *CONCRETE), s3d.material(step, *MARBLE_SHADE),
                        s3d.material(cap, *MARBLE),
                        *[s3d.material(p, *MARBLE) for p in
                          (torso, jaw, brow, eye_l, eye_r, haunch_l, haunch_r, leg_l, leg_r, foot_l, foot_r)])
