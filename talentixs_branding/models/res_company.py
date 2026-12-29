# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import api, fields, models

BRANDING_FIELDS = ("short_text", "long_text", "url", "logo")


class ResCompany(models.Model):
    _inherit = "res.company"

    # Stored values; only the root company's are used.
    talentixs_branding_short_text_root = fields.Char(
        default="Facturación electrónica por Talentixs · talentixs.com",
    )
    talentixs_branding_long_text_root = fields.Char(
        default="Documento generado con Odoo por Talentixs S.A. · "
        "www.talentixs.com",
    )
    talentixs_branding_url_root = fields.Char(
        default="https://www.talentixs.com",
    )
    talentixs_branding_logo_root = fields.Binary()

    # Effective values, read from the root company.
    talentixs_branding_short_text = fields.Char(
        string="Branding Short Text",
        compute="_compute_talentixs_branding",
        inverse="_inverse_talentixs_branding",
        compute_sudo=True,
        help="Printed on the invoice PDF footer and the POS receipt.",
    )
    talentixs_branding_long_text = fields.Char(
        string="Branding Long Text",
        compute="_compute_talentixs_branding",
        inverse="_inverse_talentixs_branding",
        compute_sudo=True,
        help="Shown on invoice emails and the invoice portal page.",
    )
    talentixs_branding_url = fields.Char(
        string="Branding URL",
        compute="_compute_talentixs_branding",
        inverse="_inverse_talentixs_branding",
        compute_sudo=True,
    )
    talentixs_branding_logo = fields.Binary(
        string="Branding Logo",
        compute="_compute_talentixs_branding",
        inverse="_inverse_talentixs_branding",
        compute_sudo=True,
        help="Empty: the Talentixs logo shipped with the module is used.",
    )

    @api.depends("root_id")
    def _compute_talentixs_branding(self):
        for company in self:
            root = company.root_id or company
            for name in BRANDING_FIELDS:
                company[f"talentixs_branding_{name}"] = root[
                    f"talentixs_branding_{name}_root"
                ]

    def _inverse_talentixs_branding(self):
        for company in self:
            root = (company.root_id or company).with_context(bin_size=False)
            vals = {
                f"talentixs_branding_{name}_root": company[f"talentixs_branding_{name}"]
                for name in BRANDING_FIELDS
            }
            root.write({
                fname: value for fname, value in vals.items() if root[fname] != value
            })
