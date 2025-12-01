from odoo import models, fields

class SaleChapterTemplate(models.Model):
    _name = 'sale.chapter.template'
    _description = 'Plantilla de Capítulo'
    name = fields.Char('Nombre', required=True)
    section_ids = fields.One2many('sale.chapter.section.template', 'chapter_template_id', string='Secciones')
    clause_ids = fields.One2many('sale.chapter.clause.template', 'chapter_template_id', string='Cláusulas por Defecto')

class SaleChapterSectionTemplate(models.Model):
    _name = 'sale.chapter.section.template'
    _description = 'Plantilla de Sección del Capítulo'

    name = fields.Char('Nombre', required=True)
    chapter_template_id = fields.Many2one('sale.chapter.template', string='Capítulo')
    line_template_ids = fields.One2many('sale.order.line.template', 'section_template_id', string='Líneas')

class SaleOrderLineTemplate(models.Model):
    _name = 'sale.order.line.template'
    _description = 'Plantilla de Línea de Pedido'

    name = fields.Char('Descripción')
    section_template_id = fields.Many2one('sale.chapter.section.template', string='Sección')
    product_id = fields.Many2one('product.product', string='Producto')
    product_uom_qty = fields.Float('Cantidad', default=1.0)
    price_unit = fields.Float('Precio Unitario', default=0.0)

class SaleChapterClauseTemplate(models.Model):
    _name = 'sale.chapter.clause.template'
    _description = 'Cláusula por defecto de plantilla de capítulo'

    name = fields.Text('Texto de la cláusula', required=True)
    chapter_template_id = fields.Many2one('sale.chapter.template', string='Plantilla de capítulo')
