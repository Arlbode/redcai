# redcai_website/__manifest__.py
{
    "name": "RED CAI Website",
    "author": "equipo de desarrollo RED CAI",
    "version": "19.0.1.0.0",
    "category": "Website",
    "summary": "Website institucional RED CAI + Servicios + Captación CRM",
    "depends": [
        "website",
        "website_crm",
        "crm",
        "documents",
    ],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/service_views.xml",
        "views/site_settings_views.xml",
        #"views/assets.xml",
        #"views/website_snippets.xml",
        "views/website_templates.xml",
        "data/crm_stages.xml",
        "data/redcai_pages.xml",
        "data/redcai_menus.xml",
        "data/demo_services.xml",
        #"data/mail_templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "redcai_website/static/src/css/redcai.css",
            "redcai_website/static/src/js/contact_form.js",
            "redcai_website/static/src/js/snippets.js", 
        ],
    },
    "installable": True,
    "application": True,
    "icon": "redcai_website,static/description/icon.png",
    "license": "LGPL-3",
}
