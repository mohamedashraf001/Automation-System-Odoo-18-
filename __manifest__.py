{
    'name': 'Pharmacy Automation',
    'version': '1.0',
    'summary': 'Automation using Cron Jobs',
    'author': 'Mohamed Ashraf',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/medicine_views.xml',
        'views/cron_log_views.xml',
        'data/cron_jobs.xml',
    ],
    'installable': True,
    'application': True,
}