from odoo import models, fields

class SaleChapterSectionTemplate(models.Model):
    _name = 'sale.chapter.section.template'
    _description = 'Plantilla de Sección de Capítulo'

    name = fields.Char(string='Nombre', required=True)
    chapter_template_id = fields.Many2one('sale.chapter.template', string='Plantilla de Capítulo', ondelete='cascade')
    line_template_ids = fields.One2many('sale.order.line.template', 'section_template_id', string='Líneas de Producto')
