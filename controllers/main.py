# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class RedcaiWebsiteController(http.Controller):

    def _settings(self):
        return request.env["redcai.site.settings"].sudo().search([], limit=1)

    def _active_services(self):
        return request.env["redcai.service"].sudo().search([("active", "=", True)], order="sequence asc")

    @http.route("/", type="http", auth="public", website=True, sitemap=True)
    def redcai_home(self, **kwargs):
        settings = self._settings()
        services = self._active_services()
        return request.render("redcai_website.redcai_home", {
            "settings": settings,
            "services": services,
        })

    @http.route("/services", type="http", auth="public", website=True, sitemap=True)
    def redcai_services(self, **kwargs):
        settings = self._settings()
        services = self._active_services()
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

        return request.render("redcai_website.redcai_service_detail", {
            "settings": settings,
            "service": service,
            "title": service.seo_title or f"{service.name} | {(settings.site_name if settings else 'RED CAI')}",
            "meta_description": service.seo_description or (service.short_pitch or ""),
        })


class RedcaiContactController(http.Controller):

    def _settings(self):
        return request.env["redcai.site.settings"].sudo().search([], limit=1)

    def _resolve_service(self, service_code):
        """
        service_code viene desde querystring /contact?service=relatic
        o desde el form (service_interest).
        Priorizamos:
        - match por service_type
        - si no existe, None
        """
        if not service_code:
            return None
        return request.env["redcai.service"].sudo().search([
            ("active", "=", True),
            ("service_type", "=", service_code),
        ], limit=1)

    @http.route("/contact", type="http", auth="public", website=True, sitemap=True)
    def redcai_contact(self, **kwargs):
        settings = self._settings()
        # Preselección del servicio por querystring: /contact?service=relatic
        service_code = (kwargs.get("service") or "").strip()
        return request.render("redcai_website.redcai_contact", {
            "settings": settings,
            "service": service_code or False,
        })

    @http.route("/gracias", type="http", auth="public", website=True, sitemap=False)
    def redcai_thank_you(self, **kwargs):
        settings = self._settings()
        return request.render("redcai_website.redcai_thank_you", {"settings": settings})

    @http.route("/contact/submit", type="http", auth="public", website=True, csrf=True, methods=["POST"])
    def redcai_contact_submit(self, **post):
        # 1) Leer campos del formulario (robusto)
        name = (post.get("name") or "").strip()
        email = (post.get("email") or "").strip()
        phone = (post.get("phone") or "").strip()
        institution = (post.get("institution") or "").strip()
        service_interest = (post.get("service_interest") or post.get("service") or "").strip()
        goal = (post.get("goal") or "").strip()
        source = (post.get("source") or "website_contact").strip()
        message = (post.get("message") or "").strip()

        # Validación mínima (evita leads basura)
        if not email and not phone:
            # Si no hay forma de contacto, devuélvelo a /contact con hint (sin romper UX)
            return request.redirect("/contact?error=missing_contact")

        # 2) Resolver servicio del catálogo (para enriquecer el lead)
        service = self._resolve_service(service_interest)

        # 3) Preparar descripción enriquecida (CRM-friendly)
        desc_lines = []
        if institution:
            desc_lines.append(f"Institución: {institution}")
        if service_interest:
            desc_lines.append(f"Servicio (código): {service_interest}")
        if service:
            desc_lines.append(f"Servicio (nombre): {service.name}")
        if goal:
            desc_lines.append(f"Objetivo: {goal}")
        if source:
            desc_lines.append(f"Origen: {source}")
        if message:
            desc_lines.append("")
            desc_lines.append("Mensaje:")
            desc_lines.append(message)

        description = "\n".join(desc_lines).strip()

        # 4) Crear Lead en CRM
        lead_name_parts = ["Solicitud Web"]
        if service:
            lead_name_parts.append(service.name)
        elif service_interest:
            lead_name_parts.append(service_interest)
        if institution:
            lead_name_parts.append(institution)

        lead_vals = {
            "name": " – ".join(lead_name_parts),
            # contact_name es el campo estándar para persona contacto
            "contact_name": name or False,
            "email_from": email or False,
            "phone": phone or False,
            # company_name es el estándar para nombre de organización
            "company_name": institution or False,
            "description": description,
            # Opcional: si quieres que vaya directo como oportunidad (depende tu pipeline)
            # "type": "lead",  # o "opportunity"
        }

        request.env["crm.lead"].sudo().create(lead_vals)

        # 5) Redirigir a Thank you
        return request.redirect("/gracias")