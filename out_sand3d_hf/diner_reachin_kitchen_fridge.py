"""Heavy-duty commercial 2-door stainless kitchen reach-in refrigerator (1380x820x2080 mm).

Carcass on 4 lockable casters, top louvered compressor shroud, red temp screen,
hollowed interior with 4 chrome shelves and food pans, two recessed hinged doors
with recessed vertical black handles.
"""
import sand3d as s3d

STEEL = ("brushed_steel", "#C2C8CE")
CHROME = ("chrome", "#DCE2E8")
DARK = ("painted_metal", "#2A2E33")
RED = ("light", "#FF3B30")
BLACK = ("plastic", "#1D1F22")


def build():
    parts = []
    n = 0
    for x in (-560, 560):
        for y in (-300, 300):
          with s3d.facets(10):
            parts.append(s3d.at(s3d.material(s3d.cylinder("caster_wheel_%d" % n, 100, 60), *BLACK), ry=90, x=x - 30, y=y, z=50))
            parts.append(s3d.at(s3d.material(s3d.cylinder("caster_hub_%d" % n, 44, 80), *CHROME), ry=90, x=x - 42, y=y, z=50))
            parts.append(s3d.at(s3d.material(s3d.box("caster_fork_%d" % n, 70, 72, 140), *DARK), x=x, y=y, z=30))
            n += 1

    carc = s3d.at(s3d.material(s3d.box("fridge_carcass", 1380, 820, 1820), *STEEL), z=140)
    carc = s3d.cut(carc, s3d.at(s3d.box("fridge_interior", 1200, 740, 1500), z=260))
    carc = s3d.cut(carc, s3d.at(s3d.box("door_opening", 1204, 130, 1480), y=-350, z=270))
    parts.append(carc)

    parts.append(s3d.at(s3d.material(s3d.box("interior_liner", 1180, 720, 14), *STEEL), z=250))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box("wire_shelf_%d" % i, 1220, 740, 20), *CHROME), z=380 + i * 340))
    parts.append(s3d.at(s3d.material(s3d.box("food_pan_a", 400, 300, 120), *STEEL), x=-200, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("food_pan_b", 400, 300, 120), *STEEL), x=200, z=1080))

    shroud = s3d.at(s3d.material(s3d.box("compressor_shroud", 1360, 800, 130), *STEEL), z=1950)
    for x in range(-500, 501, 125):
        shroud = s3d.cut(shroud, s3d.at(s3d.box("shroud_vent", 60, 40, 90), x=x, y=-400, z=1965))
    parts.append(shroud)
    parts.append(s3d.at(s3d.material(s3d.box("temp_screen", 300, 30, 90), *RED), y=-393, z=1880))

    slab_l = s3d.at(s3d.material(s3d.box("fridge_door_l", 600, 60, 1480), *STEEL), x=-302, y=-340, z=270)
    hnd_l = s3d.at(s3d.material(s3d.box("recessed_handle_l", 50, 30, 700), *BLACK), x=-540, y=-381, z=1000)
    s3d.joint("fridge_door_l", slab_l, on=s3d.bbox(carc, "-X-Z"), kind="revolute", axis="-Z", range=(0, 105))
    slab_r = s3d.at(s3d.material(s3d.box("fridge_door_r", 600, 60, 1480), *STEEL), x=302, y=-340, z=270)
    hnd_r = s3d.at(s3d.material(s3d.box("recessed_handle_r", 50, 30, 700), *BLACK), x=540, y=-381, z=1000)
    s3d.joint("fridge_door_r", slab_r, on=s3d.bbox(carc, "+X-Z"), kind="revolute", axis="Z", range=(0, 105))
    parts += [slab_l, hnd_l, slab_r, hnd_r]

    return s3d.assembly("diner_reachin_kitchen_fridge", *parts)
