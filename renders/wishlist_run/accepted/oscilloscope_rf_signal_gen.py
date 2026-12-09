"""Military olive steel RF signal generator box with vernier drum and coax port."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C5840")
ALU = ("aluminium", "#AEB4BA")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Olive steel housing (380 x 320 x 230)
    housing = s3d.at(s3d.material(s3d.box("rf_housing", 380, 320, 230), *OLIVE), z=0)
    parts.append(housing)

    # Front control panel (356 x 16 x 206) at y=-164 (spans -172..-156)
    panel = s3d.at(s3d.material(s3d.box("rf_front_panel", 356, 16, 206), *DARK), y=-164, z=12)
    parts.append(panel)

    # Large circular aluminium vernier frequency drum (d=116, h=36) at z=115, y=-182 (spans -200..-164)
    with s3d.facets(14):
        drum = s3d.at(s3d.material(s3d.cylinder("vernier_drum", 116, 36), *ALU), x=-85, y=-164, z=115, rx=90)
        parts.append(drum)

        # Output attenuator dial (d=64, h=28) at z=115, y=-172 (spans -200..-172)
        att_dial = s3d.at(s3d.material(s3d.cylinder("attenuator_dial", 64, 28), *ALU), x=75, y=-172, z=115, rx=90)
        parts.append(att_dial)

        # Coax connector (d=28, h=30) at z=48, y=-170 (spans -200..-170)
        coax = s3d.at(s3d.material(s3d.cylinder("coax_connector", 28, 30), *CHROME), x=75, y=-170, z=48, rx=90)
        parts.append(coax)

    return s3d.assembly("oscilloscope_rf_signal_gen", *parts)
