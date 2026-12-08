"""Rural kerosene fuel dispenser kiosk with analog drum counter and crank lever."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
CREAM = ("painted_metal", "#E8E2D0")
BRASS = ("brass", "#D4A446")
GLASS = ("glass", "#D8EEF2")
LIGHT = ("light", "#FFE8A0")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("kiosk_plinth", 640, 560, 80), *BLACK), z=0)
    parts.append(plinth)

    # Boxy housing (z=80..1480)
    housing = s3d.at(s3d.material(s3d.box("kiosk_housing", 560, 480, 1400), *BLUE), z=80)
    parts.append(housing)

    # Front cream faceplate + analog drum counter window
    faceplate = s3d.at(s3d.material(s3d.box("kiosk_faceplate", 480, 24, 520), *CREAM), y=-246, z=780)
    counter_win = s3d.at(s3d.material(s3d.box("drum_counter_window", 360, 20, 220), *LIGHT), y=-252, z=980)
    parts.extend([faceplate, counter_win])

    # Side crank lever on +X face
    with s3d.facets(8):
        crank_hub = s3d.at(s3d.material(s3d.cylinder("crank_hub", 48, 40), *BRASS), x=280, z=680, ry=90)
        crank_arm = s3d.at(s3d.material(s3d.box("crank_arm", 24, 24, 160), *BRASS), x=308, z=540)
        crank_knob = s3d.at(s3d.material(s3d.cylinder("crank_knob", 36, 60), *BLACK), x=308, z=520, ry=90)
        parts.extend([crank_hub, crank_arm, crank_knob])

    # Hanging nozzle on -X side
    nozzle_hose = s3d.at(s3d.material(s3d.box("nozzle_hose", 24, 24, 320), *BLACK), x=-292, y=-80, z=420)
    nozzle_gun = s3d.at(s3d.material(s3d.box("nozzle_gun", 48, 36, 120), *BRASS), x=-292, y=-80, z=320)
    parts.extend([nozzle_hose, nozzle_gun])

    # Top canopy roof (z=1480..1740)
    roof = s3d.at(s3d.material(s3d.box("kiosk_roof", 640, 560, 260), *CREAM), z=1480)
    parts.append(roof)

    return s3d.assembly("station_kerosene_pump_kiosk", *parts)
