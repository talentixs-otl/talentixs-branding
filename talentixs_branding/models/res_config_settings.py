# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    talentixs_branding_is_branch = fields.Boolean(
        compute="_compute_talentixs_branding_is_branch",
    )

    talentixs_branding_short_text = fields.Char(
        related="company_id.talentixs_branding_short_text",
        readonly=False,
    )
    talentixs_branding_long_text = fields.Char(
        related="company_id.talentixs_branding_long_text",
        readonly=False,
    )
    talentixs_branding_url = fields.Char(
        related="company_id.talentixs_branding_url",
        readonly=False,
    )
    talentixs_branding_logo = fields.Binary(
        related="company_id.talentixs_branding_logo",
        readonly=False,
    )

    @api.depends("company_id.parent_id")
    def _compute_talentixs_branding_is_branch(self):
        for settings in self:
            settings.talentixs_branding_is_branch = bool(settings.company_id.parent_id)
