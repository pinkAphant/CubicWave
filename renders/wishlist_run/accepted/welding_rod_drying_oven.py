"""Portable electrode rod-drying oven canister with clamp lid and carry bail."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
STEEL = ("brushed_steel", "#A4ACB4")
BLACK = ("rubber", "#222428")
DIAL = ("plastic", "#E8E4D8")

W, D, H = 360, 360, 620


def build():
    parts = []
    with s3d.facets(16):
        for i, (fx, fy) in enumerate([(-110, -110), (110, -110), (0, 120)]):
            foot = s3d.at(s3d.material(s3d.cylinder(f"oven_foot_{i}", 44, 24), *BLACK), x=fx, y=fy, z=0)
            parts.append(foot)

        canister = s3d.at(s3d.material(s3d.cylinder("oven_canister", 320, 440), *RED), z=24)
        parts.append(canister)

        lid = s3d.at(s3d.material(s3d.cylinder("oven_lid", 336, 36), *RED), z=464)
        parts.append(lid)

        clamp = s3d.at(s3d.material(s3d.box("lid_clamp", 48, 36, 64), *STEEL), y=-168, z=440)
        parts.append(clamp)

        for i, hx in enumerate([-120, 120]):
            bail = s3d.at(s3d.material(s3d.box(f"bail_post_{i}", 16, 16, 120), *STEEL), x=hx, z=500)
            parts.append(bail)
        bail_top = s3d.at(s3d.material(s3d.box("bail_handle", 256, 20, 20), *STEEL), z=600)
        parts.append(bail_top)

        dial = s3d.at(s3d.material(s3d.cylinder("thermostat_dial", 64, 24), *DIAL), y=-160, z=220, rx=90)
        parts.append(dial)

    return s3d.assembly("welding_rod_drying_oven", *parts)
