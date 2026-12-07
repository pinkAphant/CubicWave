"""Supermarket reverse-vending bottle and can return machine (860x920x1820mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#266A46")
WHITE = ("plastic", "#EFF2EC")
RUBBER = ("rubber", "#1E2024")
LIGHT_GREEN = ("light", "#3BE876")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    cy = 16
    # Lower hollowed bin bay (z=60..820) + upper cabinet (z=820..1820), 888mm deep -> total 920mm
    base_floor = s3d.at(s3d.material(s3d.box("kiosk_base_floor", 860, 888, 60), *GREEN), x=0, y=cy, z=0)
    side_l = s3d.at(s3d.material(s3d.box("kiosk_side_l", 70, 888, 760), *GREEN), x=-395, y=cy, z=60)
    side_r = s3d.at(s3d.material(s3d.box("kiosk_side_r", 70, 888, 760), *GREEN), x=395, y=cy, z=60)
    back_lo = s3d.at(s3d.material(s3d.box("kiosk_back_lower", 720, 120, 760), *GREEN), x=0, y=cy + 384, z=60)
    upper_cab = s3d.at(s3d.material(s3d.box("kiosk_upper_cabinet", 860, 888, 1000), *GREEN), x=0, y=cy, z=820)

    # White front bezel with circular intake chute, green status display, receipt slot
    bezel = s3d.at(s3d.material(s3d.box("upper_front_bezel", 740, 24, 860), *WHITE), x=0, y=cy - 444, z=880)
    with s3d.facets(12):
        chute = s3d.at(
            s3d.material(s3d.tube("bottle_intake_chute", 190, 146, 36), *RUBBER),
            x=-130,
            y=cy - 440,
            z=1200,
            rx=90,
        )
    status_disp = s3d.at(s3d.material(s3d.box("receipt_status_display", 220, 14, 110), *LIGHT_GREEN), x=140, y=cy - 456, z=1460)
    receipt_slot = s3d.at(s3d.material(s3d.box("receipt_ticket_slot", 120, 16, 26), *RUBBER), x=140, y=cy - 456, z=1040)

    # Hinged lower bin service door
    door_panel = s3d.at(s3d.material(s3d.box("bin_service_door_panel", 716, 24, 750), *STEEL), x=0, y=cy - 442, z=65)
    door_handle = s3d.at(s3d.material(s3d.box("bin_door_handle", 24, 20, 120), *RUBBER), x=280, y=cy - 456, z=420)
    door_grp = s3d.group("bin_service_door_group", door_panel, door_handle)
    s3d.joint(
        "bin_service_door",
        door_grp,
        on=s3d.bbox(side_l, "+X-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )

    return s3d.assembly(
        "bodega_bottle_return_kiosk",
        base_floor,
        side_l,
        side_r,
        back_lo,
        upper_cab,
        bezel,
        chute,
        status_disp,
        receipt_slot,
        door_grp,
    )
