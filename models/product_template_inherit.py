from odoo import fields,models


class ProductTemplateInherit(models.Model):
    _inherit = "product.template"

    def action_sale_order(self):
        print(self.id)
        return {
            "name": "Sale Order",
            "type": 'ir.actions.act_window',
            "res_model": "product.template.wizard",
            "view_mode": "form",
            "target": "new",
            "context": {'default_product_id': self.id,'default_unit_price': self.list_price}
        }
