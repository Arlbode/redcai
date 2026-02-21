# redcai_website/models/lead_intake.py
from odoo import models, fields

class RedcaiLeadIntake(models.Model):
    _name = "redcai.lead.intake"
    _description = "RED CAI Lead Intake (Web)"

    name = fields.Char(required=True)
    email = fields.Char(required=True)
    phone = fields.Char()
    institution = fields.Char()
    service_interest = fields.Selection([
        ("relatic", "Diagnóstico RELATIC"),
        ("mejora", "Implementación de Mejora"),
        ("xml", "XML-JATS"),
        ("formacion", "Formación"),
        ("consultoria", "Consultoría"),
    ], required=True)
    message = fields.Text()
