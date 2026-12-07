from odoo import http
from odoo.http import request
from odoo.tools import is_html_empty

from odoo.addons.website_slides.controllers.main import WebsiteSlides


class WebsiteSlidesMaintenance(WebsiteSlides):
    def _render_maintenance_page(self):
        # sudo: the message is public content for every visitor, and a logged-in
        # user outside the website's company cannot read that company otherwise.
        text = request.website.company_id.sudo().website_sale_maintenance_text
        # 503 tells search engines the outage is temporary, so they keep
        # the course pages indexed instead of the maintenance message.
        return request.render(
            "website_slides_maintenance_mode.slides_maintenance_template",
            # A cleared editor still stores "<p><br></p>", so test the content.
            {"maintenance_text": not is_html_empty(text) and text},
            status=503,
        )

    @http.route()
    def slides_channel_home(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().slides_channel_home(*args, **kwargs)

    @http.route()
    def slides_channel_all(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().slides_channel_all(*args, **kwargs)

    @http.route()
    def channel(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().channel(*args, **kwargs)

    @http.route()
    def slide_channel_invite(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().slide_channel_invite(*args, **kwargs)

    @http.route()
    def slide_view(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().slide_view(*args, **kwargs)

    @http.route()
    def slide_shared_view(self, *args, **kwargs):
        if request.website._maintenance_mode():
            return self._render_maintenance_page()
        return super().slide_shared_view(*args, **kwargs)
