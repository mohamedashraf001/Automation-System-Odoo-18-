from odoo import models, fields

class CronLog(models.Model):
    _name = 'pharmacy.cron.log'
    _description = 'Cron Logs'
    _order = 'execution_time desc'

    name = fields.Char()  # اسم الكرون
    status = fields.Selection([
        ('success', 'Success'),
        ('failed', 'Failed')
    ])
    message = fields.Text()
    execution_time = fields.Datetime(default=fields.Datetime.now)