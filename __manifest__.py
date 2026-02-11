# redcai_website/__manifest__.py
{
    "name": "RED CAI - Website",
    "version": "19.0.1.0.0",
    "category": "Website",
    "summary": "Home institucional y snippets para la Red (Odoo 19)",
    "depends": ["website"],
    "data": [
        "views/assets.xml",
        "views/snippets.xml",
        "views/pages.xml",
        "views/menus.xml",
    ],
    "demo": [],
    "license": "LGPL-3",
    "application": False,
    "installable": True,
}
