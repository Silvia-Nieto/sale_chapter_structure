from odoo import models, fields

class SaleChapterSection(models.Model):
    _name = 'sale.chapter.section'
    _description = 'Sección del Capítulo'

    name = fields.Char(string='Nombre', required=True)
    chapter_id = fields.Many2one('sale.chapter', string='Capítulo', ondelete='cascade')
    order_line_ids = fields.One2many('sale.order.line', 'section_id', string='Líneas de Producto')
