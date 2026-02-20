# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class RedcaiContactController(http.Controller):

    @http.route('/contact/submit', type='http', auth='public', website=True, csrf=True, methods=['POST'])
    def redcai_contact_submit(self, **post):
        # 1) Leer campos del formulario
        name = (post.get('name') or '').strip()
        email = (post.get('email') or '').strip()
        phone = (post.get('phone') or '').strip()
        institution = (post.get('institution') or '').strip()
        service_interest = (post.get('service_interest') or '').strip()
        message = (post.get('message') or '').strip()

        # 2) Crear Lead en CRM (captación)
        lead_vals = {
            'name': f"Contacto web - {name or 'Sin nombre'} ({service_interest or 'sin servicio'})",
            'partner_name': name,
            'email_from': email,
            'phone': phone,
            'company_name': institution,
            'description': message,
        }
        request.env['crm.lead'].sudo().create(lead_vals)

        # 3) Redirigir
        return request.redirect('/gracias')


