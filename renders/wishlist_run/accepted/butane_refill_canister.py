"""Tall pressurized painted_metal butane refill aerosol can with orange nozzle cap."""
import sand3d as s3d

METAL = ("painted_metal", "#2E5E8A")
ORANGE = ("plastic", "#E8842C")
CHROME = ("chrome", "#D0D6DC")


def build():
    with s3d.facets(12):
        # Lower rolled steel crimp rim seated at z=0
        crimp = s3d.at(
            s3d.material(s3d.cylinder("can_crimp_rim", 66, 10), *METAL),
            z=0,
        )
        # Main pressurized canister body (z=10..176)
        body = s3d.at(
            s3d.material(s3d.cylinder("canister_body", 62, 166), *METAL),
            z=10,
        )
        # Stepped chrome valve shoulder (z=176..188)
        shoulder = s3d.at(
            s3d.material(s3d.cone("valve_shoulder", 62, 12, d2=34), *CHROME),
            z=176,
        )
        # Orange plastic nozzle cap (z=188..210)
        cap = s3d.at(
            s3d.material(s3d.cylinder("nozzle_cap", 34, 22), *ORANGE),
            z=188,
        )

    return s3d.assembly("butane_refill_canister", crimp, body, shoulder, cap)
