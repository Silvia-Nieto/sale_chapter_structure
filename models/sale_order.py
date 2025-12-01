from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    #clause_ids = fields.One2many('sale.clause', 'order_id', string='Cláusulas Generales',domain=[('clause_type', '=', 'general')])
    clause_ids = fields.One2many('sale.clause', 'order_id', string="Cláusulas")

    def action_add_chapter(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Agregar Capítulo',
            'res_model': 'sale.chapter',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_order_id': self.id
            }
        }
