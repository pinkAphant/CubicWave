"""pit_lane_fuel_dump_churn_pair — 480x340x680 mm pair of quick-dump pit-lane fuel churns.

Two tall `plastic` (#eae8e0) 5-gallon racing jugs with twin side handles and
`aluminium` (#c82824) dry-break filler necks (`s3d.facets(12)`).
"""
import sand3d as s3d

PLASTIC = ("plastic", "#eae8e0")
NECK = ("aluminium", "#c82824")

JW, JD, JH = 200, 340, 560


def churn(idx, cx):
    parts = []
    body = s3d.chamfer(s3d.box(f"churn_{idx}_body", JW, JD, JH), 20)
    parts.append(s3d.at(s3d.material(body, *PLASTIC), x=cx, z=0))
    # twin side carry handles
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(
            s3d.box(f"churn_{idx}_handle_{('l' if sx < 0 else 'r')}", 24, 120, 30),
            *PLASTIC), x=cx + sx * (JW // 2 + 10), z=300))
    # dry-break filler neck + cap
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(
            s3d.cylinder(f"churn_{idx}_neck", 70, 90), *NECK),
            x=cx - 40, y=-90, z=JH))
        parts.append(s3d.at(s3d.material(
            s3d.cylinder(f"churn_{idx}_cap", 84, 30), *NECK),
            x=cx - 40, y=-90, z=JH + 90))
    return parts


def build():
    return s3d.assembly("pit_lane_fuel_dump_churn_pair",
                        *churn(0, -120), *churn(1, 120))
