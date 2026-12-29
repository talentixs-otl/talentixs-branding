# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    talentixs_branding_short_text = fields.Char(
        string="Branding Short Text",
        default="Facturación electrónica por Talentixs · talentixs.com",
        help="Printed on the invoice PDF footer and the POS receipt.",
    )
    talentixs_branding_long_text = fields.Char(
        string="Branding Long Text",
        default="Documento generado con Odoo por Talentixs S.A. · "
        "www.talentixs.com",
        help="Shown on invoice emails and the invoice portal page.",
    )
    talentixs_branding_url = fields.Char(
        string="Branding URL",
        default="https://www.talentixs.com",
    )
    talentixs_branding_logo = fields.Binary(
        string="Branding Logo",
        help="Empty: the Talentixs logo shipped with the module is used.",
    )
