from odoo import models, fields, api
from datetime import timedelta
import logging

_logger = logging.getLogger(__name__)

class Medicine(models.Model):
    _name = 'pharmacy.medicine'
    _description = 'Medicine'

    name = fields.Char(required=True)
    quantity = fields.Integer()
    expiry_date = fields.Date()
    status = fields.Selection([
        ('ok', 'OK'),
        ('expiring', 'Expiring Soon'),
        ('expired', 'Expired')
    ], default='ok')

    # =========================
    # CRON 1: Expiry Checker
    # =========================
    @api.model
    def cron_check_expiry(self):
        try:
            today = fields.Date.today()
            medicines = self.search([])

            for med in medicines:
                if med.expiry_date:
                    if med.expiry_date < today:
                        med.status = 'expired'
                    elif med.expiry_date <= today + timedelta(days=30):
                        med.status = 'expiring'

            self.log_cron("Expiry Check", "success")

        except Exception as e:
            self.log_cron("Expiry Check", "failed", str(e))

    # =========================
    # CRON 2: Auto Reorder
    # =========================
    @api.model
    def cron_auto_reorder(self):
        try:
            low_stock = self.search([('quantity', '<', 10)])

            for med in low_stock:
                _logger.info(f"Reorder for {med.name}")

            self.log_cron("Auto Reorder", "success")

        except Exception as e:
            self.log_cron("Auto Reorder", "failed", str(e))

    # =========================
    # CRON 3: Cleanup
    # =========================
    @api.model
    def cron_cleanup(self):
        try:
            old_records = self.search([
                ('create_date', '<', fields.Datetime.now() - timedelta(minutes=2))
            ])

            old_records.unlink()

            self.log_cron("Cleanup", "success")

        except Exception as e:
            self.log_cron("Cleanup", "failed", str(e))

    def log_cron(self, name, status, message=""):
        self.env['pharmacy.cron.log'].create({
            'name': name,
            'status': status,
            'message': message
        })