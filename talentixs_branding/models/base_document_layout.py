# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import fields, models


class BaseDocumentLayout(models.TransientModel):
    _inherit = "base.document.layout"

    # The layout preview renders with the wizard as `company`.
    talentixs_branding_short_text = fields.Char(
        related="company_id.talentixs_branding_short_text",
    )
    talentixs_branding_long_text = fields.Char(
        related="company_id.talentixs_branding_long_text",
    )
    talentixs_branding_url = fields.Char(
        related="company_id.talentixs_branding_url",
    )
    talentixs_branding_logo = fields.Binary(
        related="company_id.talentixs_branding_logo",
    )
