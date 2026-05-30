from odoo import models, fields, api

class PurchaseOrder(models.Model):
    # Meng-inherit model asli dan mixin engine report kita
    _name = 'purchase.order'
    _inherit = ['purchase.order', 'custom.report.mixin']

    # Mempertahankan custom logic sequence Anda
    sequence = fields.Integer(string="Sequence", copy=False, readonly=True, index=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'company_id' in vals:
                vals['sequence'] = self.env['ir.sequence'].with_company(vals['company_id']).next_by_code('purchase.order.custom.seq') or 0
            else:
                vals['sequence'] = self.env['ir.sequence'].next_by_code('purchase.order.custom.seq') or 0
        return super(PurchaseOrder, self).create(vals_list)

    @api.model
    def _get_preview_report_xml_id(self):
        """
        Menyambungkan tombol Preview ke action report spesifik PO.
        """
        return 'purchase.action_report_purchase_order'