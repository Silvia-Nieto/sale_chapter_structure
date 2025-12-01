{
    'name': 'Estructura de Capítulos en Presupuestos',
    'version': '1.0',
    'summary': 'Agrega capítulos y secciones a los presupuestos de venta',
    'author': 'Wavext',
    'category': 'Sales',
    'depends': ['sale','sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
        'views/report_saleorder_document_inherit.xml',
    ],
    'installable': True,
    'application': False,
}
