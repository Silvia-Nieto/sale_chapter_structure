from odoo import models, fields

class SaleClauseTemplate(models.Model):
    _name = 'sale.clause.template'
    _description = 'Plantilla de Cláusula'

    name = fields.Char(string='Título', required=True)
    content = fields.Text(string='Contenido')
    clause_type = fields.Selection([('general', 'General'), ('particular', 'Particular')], required=True, default='particular')
    chapter_template_id = fields.Many2one('sale.chapter.template', string='Plantilla de Capítulo', ondelete='cascade')
