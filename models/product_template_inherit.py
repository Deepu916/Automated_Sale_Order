"""Product Template Inherit"""
# -*- coding: utf-8 -*-
from odoo import models


class ProductTemplateInherit(models.Model):
    """Product Template Inherit Model"""
    _inherit = "product.template"

    def action_sale_order(self):
        """Sale Order Action"""
        return {
            "name": "Sale Order",
            "type": 'ir.actions.act_window',
            "res_model": "auto.sale.order",
            "view_mode": "form",
            "target": "new",
            "context": {'default_product_id': self.id}
        }
