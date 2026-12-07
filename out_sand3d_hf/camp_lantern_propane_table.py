"""camp_lantern_propane_table — 180x180x340 mm dual-mantle propane camping lantern.

Green painted_metal fuel fount (d=170) with brass valve knob and pump cap,
clear glass chimney cage (z=110..250) between two chrome wire struts around a
bright warm glowing mantle, stepped ventilated enamel cap, and an arched chrome
bail handle to z=340. Dynamic physics prop (1.5 kg).
"""
import sand3d as s3d

GREEN = ("painted_metal", "#3B6B4A")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#BFD9D2")
CHROME = ("chrome", "#D9DEE3")
GLOW = ("light", "#FFD98A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "fuel_fount",
    "mass_kg": {"fuel_fount": 1.5},
    "root_extras": {"propRole": "camp_lantern", "socketType": "light", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(6):
        # stepped fuel fount base
        rim = s3d.chamfer(s3d.box("fount_rim", 180, 180, 18), 8)
        parts.append(s3d.material(s3d.at(rim, z=0), *GREEN))
        fount = s3d.cylinder("fuel_fount", 170, 110)
        parts.append(s3d.material(s3d.at(fount, z=14), *GREEN))

        # brass valve knob and pump cap
        knob = s3d.cylinder("valve_knob", 28, 24)
        knob = s3d.at(knob, rx=90, x=60, y=-66, z=50)
        parts.append(s3d.material(knob, *BRASS))
        pump = s3d.cylinder("pump_cap", 34, 26)
        parts.append(s3d.material(s3d.at(pump, x=-50, y=40, z=118), *BRASS))

        # brass burner stem with glowing dual mantles
        burner = s3d.cylinder("burner_stem", 30, 56)
        parts.append(s3d.material(s3d.at(burner, z=104), *BRASS))
        mantle = s3d.sphere("mantle_glow", 64)
        parts.append(s3d.material(s3d.at(mantle, z=150), *GLOW))

        # clear glass chimney cage
        with s3d.facets(8):
            chimney = s3d.tube("glass_chimney", 126, 112, 140)
        parts.append(s3d.material(s3d.at(chimney, z=110), *GLASS))

        # chrome wire guard struts
        for side, xc in (("west", -68), ("east", 68)):
            strut = s3d.cylinder(f"guard_strut_{side}", 12, 140)
            parts.append(s3d.material(s3d.at(strut, x=xc, y=0, z=110), *CHROME))

        # stepped ventilated enamel cap
        vent_lo = s3d.cone("vent_cone", 150, 40, d2=96)
        parts.append(s3d.material(s3d.at(vent_lo, z=246), *GREEN))
        vent_hi = s3d.cylinder("vent_top", 96, 20)
        parts.append(s3d.material(s3d.at(vent_hi, z=282), *GREEN))

        # arched chrome wire bail handle
        with s3d.facets(5):
            bail = s3d.torus("bail_handle", 96, 10)
        bail = s3d.cut(bail, s3d.at(s3d.box("bail_cut", 140, 140, 20), y=-70, z=-10))
        bail = s3d.at(bail, rx=90, x=0, y=0, z=288)
        parts.append(s3d.material(bail, *CHROME))

    return s3d.assembly("camp_lantern_propane_table", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_lantern_propane_table.glb")
