{
    'name': 'REDCAI Website',
    'version': '1.0',
    'depends': ['website', 'crm'],
    'data': [
        'security/ir.model.access.csv',
        'data/service_data.xml',
        'data/crm_stage_data.xml',
        'views/menu.xml',
        'views/service_views.xml',
        'views/website_templates.xml',
        'views/assets.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'redcai_website/static/src/css/style.css',
            'redcai_website/static/src/js/form.js',
        ],
    },
    'installable': True,
}

