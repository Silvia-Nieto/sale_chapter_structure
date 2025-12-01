from odoo import models, fields

class SaleOrderLineTemplate(models.Model):
    _name = 'sale.order.line.template'
    _description = 'Plantilla de Línea de Producto'

    product_id = fields.Many2one('product.product', string='Producto', required=True)
    product_uom_qty = fields.Float(string='Cantidad', default=1)
    price_unit = fields.Float(string='Precio Unitario')
    section_template_id = fields.Many2one('sale.chapter.section.template', string='Plantilla de Sección', ondelete='cascade')
