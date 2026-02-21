# redcai_website/models/service.py
from odoo import models, fields

class RedcaiService(models.Model):
    _name = "redcai.service"
    _description = "RED CAI Service"
    _order = "sequence, name"

    active = fields.Boolean(default=True)
    sequence = fields.Integer(default=10)

    name = fields.Char(required=True)
    slug = fields.Char(help="URL slug. Ej: diagnostico-relatic", required=True)
    short_pitch = fields.Char(help="1 línea institucional (card).")
    description_html = fields.Html(string="Contenido (Landing)")

    service_type = fields.Selection([
        ("relatic", "Diagnóstico RELATIC"),
        ("mejora", "Implementación de Mejora"),
        ("xml", "XML-JATS"),
        ("formacion", "Formación"),
        ("consultoria", "Consultoría"),
    ], required=True)

    cta_label = fields.Char(default="Solicitar evaluación")
    cta_anchor = fields.Char(help="Anchor o parámetro para preselección en contacto. Ej: relatic")

    # SEO
    seo_title = fields.Char()
    seo_description = fields.Char()
