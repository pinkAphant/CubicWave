"""pit_lane_fuel_dump_churn_pair — 480x340x680 mm pair of quick-dump pit-lane fuel churns.

Two tall `plastic` (#eae8e0) 5-gallon racing jugs with twin side handles and
`aluminium` (#c82824) dry-break filler necks (`s3d.facets(12)`).
"""
import sand3d as s3d

PLASTIC = ("plastic", "#eae8e0")
ALU = ("aluminium", "#c82824")

JW, JD, JH = 200, 200, 560


def churn(name, x):
    body = s3d.at(s3d.material(s3d.box(name + "_body", JW, JD, JH), *PLASTIC), x=x, z=0)
    parts = [body]
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(
                s3d.box(f"{name}_handle_{sx}", 24, 120, 24), *PLASTIC),
                x=x + sx * (JW / 2 + 12), z=JH - 120))
        parts.append(s3d.at(s3d.material(
            s3d.cylinder(f"{name}_filler_neck", 60, 120), *ALU),
            x=x + 40, z=JH))
        parts.append(s3d.at(s3d.material(
            s3d.cylinder(f"{name}_filler_cap", 76, 24), *ALU),
            x=x + 40, z=JH + 120))
    return s3d.assembly(name, *parts)


def build():
    return s3d.assembly("pit_lane_fuel_dump_churn_pair",
                        churn("churn_l", -120), churn("churn_r", 120))
