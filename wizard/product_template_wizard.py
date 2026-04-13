from odoo import  fields, models,api


class ProductTemplateWizard(models.TransientModel):
    _name = "product.template.wizard"


    product_id = fields.Many2one('product.template',string="Product Name")
    customer_id = fields.Many2one('res.partner', string="Customer")
    quantity = fields.Integer(string="Quantity",default=1)
    unit_price = fields.Float(string="Price")
    price = fields.Float(string="Price")

    @api.onchange('quantity')
    def onchange_quantity(self):
            self.price = self.quantity * self.unit_price
    def action_confirm(self):
        sale_order = self.env['sale.order'].search([('partner_id','=',self.customer_id.id),
                                            ('state','=','draft')], limit=1)
        sale_order_line = self.env['sale.order.line'].search([('order_id','=',sale_order.id),
                                            ('state','=','draft')])

        if sale_order:
            for product in sale_order_line:
                if product.product_template_id.id == self.product_id.id:
                    product.product_uom_qty += self.quantity
        else:
            sale_order.create({
                'partner_id': self.customer_id.id,
            })
            # self.env['sale.order.line'].create({
            #     'order_id': sale_order.id,
            #     'product_id': self.product_id.id,
            #     'product_uom_qty': self.quantity,
            #     'price_unit': self.price,
            # })

    def action_cancel(self):
        self.env['sale.order'].action_cancel()
