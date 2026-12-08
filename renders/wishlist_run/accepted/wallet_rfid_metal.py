"""Slim tactical RFID-blocking metal cardholder wallet with elastic cash strap."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#32363E")
FABRIC = ("fabric", "#D95B26")
CARD_BLUE = ("plastic", "#2A68A8")
CARD_RED = ("plastic", "#C83828")


def build():
    # Chamfered aluminium cardholder body (86 x 56 x 10 at z=0)
    body = s3d.at(
        s3d.material(s3d.box("wallet_body", 86, 56, 10), *ALUMINIUM),
        z=0,
    )

    # Fanned card edges protruding from top edge (y=+28)
    card_1 = s3d.at(
        s3d.material(s3d.box("card_edge_blue", 54, 10, 2), *CARD_BLUE),
        x=-4,
        y=23,
        z=4,
    )
    card_2 = s3d.at(
        s3d.material(s3d.box("card_edge_red", 48, 10, 2), *CARD_RED),
        x=4,
        y=23,
        z=6,
    )

    # Elastic orange cash strap wrapping around left side
    strap = s3d.at(
        s3d.material(s3d.box("elastic_cash_strap", 22, 56, 14), *FABRIC),
        x=-28,
        y=0,
        z=0,
    )

    return s3d.assembly("wallet_rfid_metal", body, card_1, card_2, strap)
