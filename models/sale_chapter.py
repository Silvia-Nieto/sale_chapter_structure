from odoo import models, fields, api
import logging
#Config logger
_logger= logging.getLogger(__name__)

class SaleChapter(models.Model):
    _name = 'sale.chapter'
    _description = 'Capítulo de Presupuesto'

    name = fields.Char('Nombre', required=True)  # Identificador del capítulo
    order_id = fields.Many2one('sale.order', string='Presupuesto')  # Relación con el presupuesto
    #section_ids = fields.One2many('sale.chapter.section', 'chapter_id', string='Secciones')  # Secciones del capítulo
    particular_clause_ids = fields.One2many('sale.clause', 'chapter_id', string='Cláusulas Particulares',domain=[('clause_type', '=', 'particular')])
    template_id = fields.Many2one('sale.chapter.template', string='Plantilla')

    @api.model
    def create(self, vals):
        chapter = super().create(vals)
        order = chapter.order_id

        # 1) Calculamos la siguiente secuencia libre
        last_seq = max(order.order_line.mapped('sequence') or [0])
        seq = last_seq + 1

        # Crear línea tipo nota (capítulo) con secuencia
        chapter_line = order.order_line.create({
            'order_id': order.id,
            'display_type': 'line_note',
            'name': chapter.name,
            'sequence': seq,
        })
        # 3) Si existe plantilla, para cada sección y producto aumentamos seq
        if chapter.template_id:
            for sec in chapter.template_id.section_ids:
                seq += 1
                section_line = self.env['sale.order.line'].create({
                    'order_id': order.id,
                    'display_type': 'line_section',
                    'name': sec.name,
                    'sequence': seq,
                })
                for line in sec.line_template_ids:
                    seq += 1
                    self.env['sale.order.line'].create({
                        'order_id': order.id,
                        'product_id': line.product_id.id,
                        'name': line.name or line.product_id.name,
                        'product_uom_qty': line.product_uom_qty,
                        'price_unit': line.price_unit,
                        'sequence': seq,
                    })
            # Cargar cláusulas de la plantilla
            for clause in chapter.template_id.clause_ids:
                new_clause = self.env['sale.clause'].create({
                    'name': clause.name,
                    'clause_type': 'particular',
                    'chapter_id': chapter.id,
                    'order_id': order.id,
                    'is_system': True,
                })
                _logger.info(f"Created clause particular {new_clause.id} for chapter {chapter.id} and order {order.id}")
        return chapter
