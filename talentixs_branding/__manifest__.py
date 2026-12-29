# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
{
    "name": "Branding Talentixs",
    "summary": "Pie de marca Talentixs en facturas PDF, correos y portal",
    "version": "18.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "Talentixs S.A.",
    "website": "https://www.talentixs.com",
    "license": "LGPL-3",
    "depends": ["account", "portal", "mail"],
    "data": [
        "views/res_config_settings_views.xml",
        "views/report_templates.xml",
        "views/mail_templates.xml",
        "views/portal_templates.xml",
    ],
    "installable": True,
}
