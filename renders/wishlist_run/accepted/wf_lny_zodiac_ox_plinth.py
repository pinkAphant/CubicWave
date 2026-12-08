"""Lunar New Year zodiac statue: basalt plinth with a broad-shouldered brass water-ox."""
import sand3d as s3d

BRASS = ("brass", "#B58338")
BASALT = ("rock", "#3A3F45")


def build():
    parts = []
    # 360x500x200 mm basalt plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("basalt_plinth", 360, 500, 200), *BASALT), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        # broad-shouldered water-ox body (z=200..560)
        body = s3d.at(s3d.material(s3d.cylinder("ox_body", 300, 360), *BRASS),
                      y=180, z=410, rx=90)
        # haunches
        haunch_l = s3d.at(s3d.material(s3d.sphere("ox_haunch_l", 170), *BRASS),
                          x=-110, y=120, z=200)
        haunch_r = s3d.at(s3d.material(s3d.sphere("ox_haunch_r", 170), *BRASS),
                          x=110, y=120, z=200)
        # front legs planted on the plinth top
        leg_fl = s3d.at(s3d.material(s3d.cylinder("ox_leg_fl", 60, 220), *BRASS),
                        x=-80, y=-120, z=200)
        leg_fr = s3d.at(s3d.material(s3d.cylinder("ox_leg_fr", 60, 220), *BRASS),
                        x=80, y=-120, z=200)
        # lowered head (z=560..700)
        head = s3d.at(s3d.material(s3d.box("ox_head", 150, 170, 140), *BRASS),
                      y=-230, z=560)
        muzzle = s3d.at(s3d.material(s3d.box("ox_muzzle", 110, 90, 80), *BRASS),
                        y=-330, z=570)
        # swept crescent horns reaching z=860
        horn_l = s3d.at(s3d.material(s3d.cone("ox_horn_l", 60, 180, d2=16), *BRASS),
                        x=-90, y=-200, z=680, ry=-35)
        horn_r = s3d.at(s3d.material(s3d.cone("ox_horn_r", 60, 180, d2=16), *BRASS),
                        x=90, y=-200, z=680, ry=35)
        # tail
        tail = s3d.at(s3d.material(s3d.cylinder("ox_tail", 40, 200), *BRASS),
                      y=250, z=430, rx=-30)
        parts += [body, haunch_l, haunch_r, leg_fl, leg_fr, head, muzzle,
                  horn_l, horn_r, tail]
    return s3d.assembly("wf_lny_zodiac_ox_plinth", *parts)
