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
        ir_binary = request.env["ir.binary"]
        if not company:
            return ir_binary._get_placeholder_stream(DEFAULT_LOGO).get_response()
        stream = ir_binary._get_image_stream_from(
            company, "talentixs_branding_logo", placeholder=DEFAULT_LOGO,
        )
        return stream.get_response()
