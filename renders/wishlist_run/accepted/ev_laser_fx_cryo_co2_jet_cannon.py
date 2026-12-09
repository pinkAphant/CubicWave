"""Angled stage-edge CO2 cryo nozzle with braided hose and brass solenoid valve."""
import sand3d as s3d

STEEL = ("steel", "#3A4048")
BRASS = ("brass", "#D4A83A")
HOSE = ("rubber", "#1E2228")
FROST = ("light", "#88E8FF")


def build():
    parts = []
    with s3d.facets(12):
        # Heavy steel stage-edge base plate seated at z=0
        base_plate = s3d.at(s3d.material(s3d.box("stage_base_plate", 220, 220, 24), *STEEL), z=0)
        # Vertical steel mount post
        mount_post = s3d.at(s3d.material(s3d.box("mount_post", 64, 64, 180), *STEEL), z=24)
        # Brass solenoid valve block + pressure gauge
        solenoid = s3d.at(s3d.material(s3d.box("brass_solenoid_valve", 110, 90, 96), *BRASS), x=68, z=120)
        gauge = s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 56, 28), *BRASS), x=124, z=168, ry=90)
        # Angled CO2 cryo nozzle barrel + flared frost tip
        nozzle_body = s3d.at(s3d.material(s3d.cylinder("cryo_nozzle_body", 76, 260), *STEEL), x=-20, z=240, ry=-32)
        nozzle_tip = s3d.at(s3d.material(s3d.cone("cryo_nozzle_tip", 76, 120, d2=110), *FROST), x=110, z=420, ry=-32)
        # Braided high-pressure hose looping from solenoid to nozzle base
        hose = s3d.wire("braided_co2_hose", [
            (68, 0, 120),
            (160, 0, 80),
            (180, 0, 180),
            (100, 0, 260),
            (-20, 0, 240),
        ], 28)
        hose = s3d.material(hose, *HOSE)
        parts.extend([base_plate, mount_post, solenoid, gauge, nozzle_body, nozzle_tip, hose])
    return s3d.assembly("ev_laser_fx_cryo_co2_jet_cannon", *parts)
