from odoo import models, fields

class SaleClause(models.Model):
    _name = 'sale.clause'
    _description = 'Cláusula'

    name = fields.Char(string='Título', required=True)
    content = fields.Text(string='Contenido')

    clause_type = fields.Selection([('general', 'General'), ('particular', 'Particular')],required=True)
    order_id = fields.Many2one('sale.order', string='Presupuesto')
    chapter_id = fields.Many2one('sale.chapter', string='Capítulo')
    is_system = fields.Boolean('Sistema', default=False, help='Cláusulas del sistema no pueden ser eliminadas manualmente.')

    def unlink(self):
        for clause in self:
            if clause.is_system:
                raise UserError("No se puede eliminar una cláusula del sistema.")
        return super().unlink()

