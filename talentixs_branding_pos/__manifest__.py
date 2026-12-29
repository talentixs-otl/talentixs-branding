# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
{
    "name": "Branding Talentixs - Punto de Venta",
    "summary": "Pie de marca Talentixs en el ticket del Punto de Venta",
    "version": "19.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Talentixs S.A.",
    "website": "https://www.talentixs.com",
    "license": "LGPL-3",
    "depends": ["talentixs_branding", "point_of_sale"],
    "assets": {
        "point_of_sale._assets_pos": [
            "talentixs_branding_pos/static/src/app/**/*",
        ],
    },
    "installable": True,
    "auto_install": True,
}
