# redcai_website/models/site_settings.py
from odoo import models, fields

class RedcaiSiteSettings(models.Model):
    _name = "redcai.site.settings"
    _description = "RED CAI Website Settings"
    _rec_name = "site_name"

    site_name = fields.Char(default="RED CAI", required=True)

    hero_title = fields.Char(default="Red de Colaboración Académica, Investigativa y Visibilidad Científica")
    hero_subtitle = fields.Text(default="Fortalecemos calidad editorial, certificación y visibilidad internacional de revistas académicas.")
    hero_cta_primary_label = fields.Char(default="Solicitar diagnóstico editorial")
    hero_cta_primary_url = fields.Char(default="/contact?service=relatic")
    hero_cta_secondary_label = fields.Char(default="Conocer metodología")
    hero_cta_secondary_url = fields.Char(default="/metodologia")

    authority_block_title = fields.Char(default="Rigor institucional y estándares")
    authority_block_body = fields.Text(default="Metodología estructurada, evidencias documentales y acompañamiento técnico-editorial orientado a resultados.")

    # ===== Email settings (Opción 2) =====
    enable_email_notifications = fields.Boolean(
        string="Habilitar notificaciones por email",
        default=False,
        help="Si está activo: envía email al equipo y confirmación al cliente cuando se envía el formulario."
    )
    contact_recipient_emails = fields.Char(
        string="Emails destinatarios (equipo)",
        help="Separados por coma. Ej: ventas@redcai.org, contacto@redcai.org"
    )
    contact_from_email = fields.Char(
        string="Email FROM (Microsoft 365)",
        help="Debe ser una cuenta real configurada en Microsoft 365. Ej: contacto@redcai.org"
    )
    
    footer_claim = fields.Char(default="La ciencia que se comparte, trasciende.")
