"""European hexagonal civic bulletin kiosk (1400x1400x3150 mm): stepped concrete
skirt, dark-green painted-metal drum with five recessed poster frames and one
real showcase bay with a hinged brass-and-glass service door revealing a cork
pinboard, ribbed copper dome and brass finial."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
GREEN = ("painted_metal", "#1E4D3A")
BRASS = ("brass", "#C9963B")
GLASS = ("glass", "#AFD8E0")
PINE = ("pine", "#C9A566")
COPPER = ("copper", "#B0653A")

BASE_H = 460
DRUM_D, DRUM_Z, DRUM_H = 1120, 460, 1900
BAY_W, BAY_H, BAY_Z = 560, 960, 900


def build():
    with s3d.facets(16):
        skirt_lo = s3d.at(s3d.cylinder("skirt_lower", 1400, 240), z=0)
    skirt_lo = s3d.material(skirt_lo, *CONCRETE)
    with s3d.facets(6):
        skirt_hi = s3d.cylinder("skirt_upper", 1220, 220)
    skirt_hi = s3d.at(skirt_hi, z=240)
    skirt_hi = s3d.material(skirt_hi, *CONCRETE)

    with s3d.facets(6):
        drum = s3d.cylinder("kiosk_drum", DRUM_D, DRUM_H)
    drum = s3d.at(drum, z=DRUM_Z)
    # five recessed poster frames (skip +Y showcase bay at 90 deg)
    for i, ang in enumerate([30, 150, 210, 270, 330]):
        a = math.radians(ang)
        fx, fy = (DRUM_D / 2 - 30) * math.cos(a), (DRUM_D / 2 - 30) * math.sin(a)
        frame_cut = s3d.at(s3d.box(f"poster_recess_{i}", 380, 120, 820),
                           rz=ang - 90, x=fx, y=fy, z=DRUM_Z + 540)
        drum = s3d.cut(drum, frame_cut)
    # real recessed showcase bay on +Y
    bay_cut = s3d.at(s3d.box("showcase_bay_cut", BAY_W, 240, BAY_H),
                     x=0, y=DRUM_D / 2 - 60, z=BAY_Z)
    drum = s3d.cut(drum, bay_cut)
    drum = s3d.material(drum, *GREEN)

    # cork-colored pine pinboard inside the bay
    board = s3d.at(s3d.box("pinboard", BAY_W - 60, 24, BAY_H - 60),
                   x=0, y=392, z=BAY_Z + 30)
    board = s3d.material(board, *PINE)

    # hinged brass-and-glass service door (closed position in the bay mouth)
    frame = s3d.box("door_frame", BAY_W - 20, 30, BAY_H - 20)
    frame = s3d.cut(frame, s3d.at(s3d.box("door_frame_cut", BAY_W - 120, 60, BAY_H - 120), z=50))
    frame = s3d.at(frame, x=0, y=470, z=BAY_Z + 10)
    frame = s3d.material(frame, *BRASS)
    pane = s3d.at(s3d.box("door_glass_pane", BAY_W - 130, 12, BAY_H - 130),
                  x=0, y=470, z=BAY_Z + 55)
    pane = s3d.material(pane, *GLASS)
    with s3d.facets(8):
        knob = s3d.at(s3d.sphere("door_knob", 40), x=BAY_W / 2 - 60, y=500, z=BAY_Z + BAY_H / 2)
    knob = s3d.material(knob, *BRASS)
    door = s3d.group("poster_case_door", frame, pane, knob)
    s3d.joint("poster_case_door_hinge", door, on=s3d.bbox(drum, "-X+Y"),
              kind="revolute", axis="Z", range=(0, 105))

    with s3d.facets(12):
        dome = s3d.cone("copper_dome", 1240, 560, d2=200)
    dome = s3d.at(dome, z=2360)
    dome = s3d.material(dome, *COPPER)
    with s3d.facets(12):
        dome_cap = s3d.dome("copper_dome_cap", 320, 80)
    dome_cap = s3d.at(dome_cap, z=2920)
    dome_cap = s3d.material(dome_cap, *COPPER)

    with s3d.facets(8):
        finial = s3d.at(s3d.cylinder("finial_spire", 60, 120), z=3000)
    finial = s3d.material(finial, *BRASS)
    with s3d.facets(10):
        finial_ball = s3d.sphere("finial_ball", 90)
    finial_ball = s3d.at(finial_ball, z=3060)
    finial_ball = s3d.material(finial_ball, *BRASS)

    return s3d.assembly("mon_kiosk_bulletin_civic",
                        skirt_lo, skirt_hi, drum, board, door,
                        dome, dome_cap, finial, finial_ball)
