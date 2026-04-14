# -*- coding: utf-8 -*-
"""Product template wizard"""
from odoo import  fields, models,api


class AutoSaleOrder(models.TransientModel):
    """Product Template Wizard"""
    _name = "auto.sale.order"


    product_id = fields.Many2one('product.template', string="Product Name")
    variant_id = fields.Many2one('product.product', string="Variant", required=True)
    customer_id = fields.Many2one('res.partner', string="Customer")
    quantity = fields.Integer(string="Quantity", default=1)
    price = fields.Float(string="Price")

    @api.onchange('product_id')
    def onchange_product_id(self):
        """Onchange product id"""
        self.variant_id = self.env['product.product'].search([
            ('product_tmpl_id', '=', self.product_id)], limit=1)

    @api.onchange('quantity', 'variant_id')
    def onchange_quantity(self):
        """Onchange quantity"""
        self.price = self.quantity * self.variant_id.lst_price

    def action_confirm(self):
        """Action confirm"""
        sale_order = self.env['sale.order']
        sale_order_line = self.env['sale.order.line']
        order = sale_order.search([('partner_id', '=', self.customer_id.id), ('state','=','draft')], limit=1)
        if not order:
            order = sale_order.create({'partner_id':self.customer_id.id})
        line = sale_order_line.search([
            ('order_id', '=', order.id), ('product_id', '=' , self.variant_id.id)], limit=1)
        if line:
            line.product_uom_qty += self.quantity
        else:
            sale_order_line.create({
                'order_id':order.id,
                'product_id':self.variant_id.id,
                'product_uom_qty':self.quantity,
                'price_unit':self.variant_id.lst_price,
            })

        if order:
            order.action_confirm()
            order._create_invoices()
            order.invoice_ids.action_post()

    def action_cancel(self):
        """Action cancel"""

