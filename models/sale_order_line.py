from odoo import models, fields, api

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    section_id = fields.Many2one('sale.chapter.section', string='Sección')
    condiciones_particulares = fields.Html(string='Condiciones Particulares')
