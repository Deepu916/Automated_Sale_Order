{
    'name': 'Automated Sale Order',
    'version': '19.0.0.1.0',
    'installable': True,
    'data': [
        'security/ir.model.access.csv',
        'views/product_template_wizard_view.xml',
        'views/product_template_inherit_view.xml',
    ],
    'depends': ['product','sale']
}