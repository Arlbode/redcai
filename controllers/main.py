# redcai_website/controllers/main.py
from odoo import http
from odoo.http import request

class RedcaiWebsiteController(http.Controller):

    def _settings(self):
        return request.env["redcai.site.settings"].sudo().search([], limit=1)

    @http.route("/", type="http", auth="public", website=True, sitemap=True)
    def redcai_home(self, **kwargs):
        settings = self._settings()
        services = request.env["redcai.service"].sudo().search([("active", "=", True)], order="sequence asc")
        return request.render("redcai_website.redcai_home", {
            "settings": settings,
            "services": services,
        })

    @http.route("/services", type="http", auth="public", website=True, sitemap=True)
    def redcai_services(self, **kwargs):
        settings = self._settings()
        services = request.env["redcai.service"].sudo().search([("active", "=", True)], order="sequence asc")
        return request.render("redcai_website.redcai_services", {
            "settings": settings,
            "services": services,
        })

    @http.route("/services/<string:slug>", type="http", auth="public", website=True, sitemap=True)
    def redcai_service_detail(self, slug, **kwargs):
        settings = self._settings()
        service = request.env["redcai.service"].sudo().search([("slug", "=", slug), ("active", "=", True)], limit=1)
        if not service:
            return request.not_found()

        # SEO dinámico (sin depender del editor)
        values = {
            "settings": settings,
            "service": service,
            "title": service.seo_title or f"{service.name} | {settings.site_name if settings else 'RED CAI'}",
            "meta_description": service.seo_description or (service.short_pitch or ""),
        }
        return request.render("redcai_website.redcai_service_detail", values)


