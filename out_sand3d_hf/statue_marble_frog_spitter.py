"""Marble spitting-frog fountain with arched jet and catch trough (880x1120x940 mm)."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 880, 1120, 940
ROCK = ("rock", "#666C62")
MOSS = ("moss", "#536F3D")
MARBLE = ("marble", "#DCD9CE")
BRASS = ("brass", "#C99B45")
WATER = ("water", "#72C9DE")


def build():
    with s3d.facets(8):
        rock = s3d.at(s3d.cylinder("eight_facet_rock_pedestal", WIDTH, 220), y=-120, z=0)
        moss = s3d.at(s3d.cylinder("mossy_lily_pad_cap", 820, 60), y=-120, z=220)
        body = s3d.at(s3d.sphere("crouched_frog_body", 570), y=-100, z=280)
        head = s3d.chamfer(s3d.at(s3d.box("forward_tilted_frog_head", 500, 390, 300), y=-260, z=590, rx=8), 60)
        jaw = s3d.chamfer(s3d.at(s3d.box("open_frog_lower_jaw", 390, 250, 100), y=-400, z=580), 25)
        mouth = s3d.at(s3d.box("recessed_open_mouth_cutter", 250, 150, 120), y=-475, z=650)
        head = s3d.cut(head, mouth)
        eye_l = s3d.at(s3d.sphere("frog_eye_l", 150), x=-155, y=-260, z=790)
        eye_r = s3d.at(s3d.sphere("frog_eye_r", 150), x=155, y=-260, z=790)
        haunch_l = s3d.at(s3d.sphere("folded_frog_haunch_l", 330), x=-245, y=-30, z=280)
        haunch_r = s3d.at(s3d.sphere("folded_frog_haunch_r", 330), x=245, y=-30, z=280)
        leg_l = s3d.at(s3d.cylinder("frog_front_leg_l", 100, 300), x=-145, y=-300, z=280, rx=-18)
        leg_r = s3d.at(s3d.cylinder("frog_front_leg_r", 100, 300), x=145, y=-300, z=280, rx=-18)
        nozzle = s3d.at(s3d.cylinder("short_brass_spout_nozzle", 70, 150), y=-380, z=650, rx=90)
        trough_outer = s3d.at(s3d.cylinder("scalloped_catch_trough", 420, 180), y=350, z=80)
        trough = s3d.shell(trough_outer, 38, open="+Z")
        scallops = []
        for x, y in ((-170, 350), (170, 350), (0, 180), (0, 520)):
            scallops.append(s3d.at(s3d.sphere("trough_scallop", 130), x=x, y=y, z=85))
        trough = s3d.cut(trough, *scallops)
        jet_points = [(0, -455, 690), (0, -350, 820), (0, -80, 850),
                      (0, 170, 690), (0, 350, 270)]
        jets = [s3d.wire(f"arching_water_jet_segment_{i}", [a, b], 34)
                for i, (a, b) in enumerate(zip(jet_points, jet_points[1:]))]
    return s3d.assembly("statue_marble_frog_spitter",
                        s3d.material(rock, *ROCK), s3d.material(moss, *MOSS),
                        *[s3d.material(p, *MARBLE) for p in
                          (body, head, jaw, eye_l, eye_r, haunch_l, haunch_r, leg_l, leg_r, trough)],
                        s3d.material(nozzle, *BRASS), *[s3d.material(jet, *WATER) for jet in jets])
