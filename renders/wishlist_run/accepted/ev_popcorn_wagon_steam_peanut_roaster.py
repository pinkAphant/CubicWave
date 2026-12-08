"""Stylized low-poly brass boiler-drum peanut roaster wagon with chimney and spoked wheels."""
import sand3d as s3d

BRASS = ("brass", "#D4A83A")
STEEL = ("steel", "#383E45")
RUBBER = ("rubber", "#22252A")
WALNUT = ("walnut", "#5A3820")
RED = ("painted_metal", "#B83228")

WIDTH = 1500
DEPTH = 940
HEIGHT = 2120


def build():
    parts = []
    with s3d.facets(12):
        # 4 spoked wheels at z=0 (d=360, rx=90 centers Z at 180)
        for wx in (-560, 560):
            for wy in (-420, 420):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 360, 60), *RUBBER),
                    x=wx,
                    y=wy,
                    z=180,
                    rx=90,
                )
                hub = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_hub_{wx}_{wy}", 120, 76), *BRASS),
                    x=wx,
                    y=wy,
                    z=180,
                    rx=90,
                )
                parts.extend([wheel, hub])

        # Wagon chassis deck (z=220..280)
        chassis = s3d.at(
            s3d.material(s3d.box("wagon_chassis", 1360, 780, 60), *WALNUT),
            z=220,
        )
        parts.append(chassis)

        # Polished brass boiler drum (d=620, h=680 at z=280..960)
        boiler = s3d.at(
            s3d.material(s3d.cylinder("brass_boiler_drum", 620, 680), *BRASS),
            z=280,
        )
        # Boiler top dome cap
        dome = s3d.at(
            s3d.material(s3d.cylinder("boiler_dome_cap", 660, 60), *BRASS),
            z=960,
        )
        parts.extend([boiler, dome])

        # Tall steel chimney stack + whistle valve reaching z=2120
        chimney = s3d.at(
            s3d.material(s3d.cylinder("steel_chimney_stack", 140, 1080), *STEEL),
            x=340,
            y=0,
            z=280,
        )
        chimney_cap = s3d.at(
            s3d.material(s3d.cone("chimney_flare", 140, 120, d2=240), *STEEL),
            x=340,
            y=0,
            z=1360,
        )
        whistle = s3d.at(
            s3d.material(s3d.cylinder("brass_whistle_valve", 48, 160), *BRASS),
            x=340,
            y=0,
            z=1480,
        )
        whistle_bell = s3d.at(
            s3d.material(s3d.sphere("whistle_bell", 72), *BRASS),
            x=340,
            y=0,
            z=1640,
        )
        parts.extend([chimney, chimney_cap, whistle, whistle_bell])

        # Side crank handle
        crank_arm = s3d.at(
            s3d.material(s3d.box("boiler_crank_arm", 180, 24, 24), *STEEL),
            x=420,
            y=0,
            z=620,
        )
        crank_grip = s3d.at(
            s3d.material(s3d.cylinder("boiler_crank_grip", 44, 120), *WALNUT),
            x=510,
            y=0,
            z=572,
        )
        parts.extend([crank_arm, crank_grip])

        # Twin rear pull handles reaching y=+470 (total depth 940 mm)
        for hx in (-420, 420):
            handle = s3d.at(
                s3d.material(s3d.box(f"pull_handle_{hx}", 36, 220, 36), *WALNUT),
                x=hx,
                y=360,
                z=760,
            )
            parts.append(handle)

    return s3d.assembly("ev_popcorn_wagon_steam_peanut_roaster", *parts)
