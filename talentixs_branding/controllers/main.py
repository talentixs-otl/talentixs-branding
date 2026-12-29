# -*- coding: utf-8 -*-
# Copyright 2026 Talentixs S.A.
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import http
from odoo.http import request

DEFAULT_LOGO = "talentixs_branding/static/src/img/talentixs_logo.png"


class TalentixsBranding(http.Controller):

    @http.route(
        "/talentixs_branding/logo/<int:company_id>",
        type="http",
        auth="public",
    )
    def branding_logo(self, company_id, **kwargs):
        """Public logo for emails and portal; falls back to the module logo."""
        company = request.env["res.company"].sudo().browse(company_id).exists()
        if not company:
            return request.not_found()
        stream = request.env["ir.binary"]._get_image_stream_from(
            company.root_id or company,
            "talentixs_branding_logo_root",
            placeholder=DEFAULT_LOGO,
        )
        return stream.get_response()
