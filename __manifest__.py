{
    'name': 'Automated Sale Order',
    'version': '19.0.0.1.0',
    'application': True,
    'installable': True,
    'summary': 'Automated Sale Order',
    'description': """Automatic Sale order creation from product""",
    'data': [
        'security/ir.model.access.csv',
        'wizard/auto_sale_order_views.xml',
        'views/product_template_inherit_views.xml',
    ],
    'depends': ['product','sale']
}