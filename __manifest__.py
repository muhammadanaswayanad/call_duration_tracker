# -*- coding: utf-8 -*-
{
    'name': 'Call Duration Tracker',
    'version': '17.0.1.0.0',
    'category': 'CRM',
    'summary': 'Manual call duration tracking with timer functionality for CRM leads',
    'description': """
        Call Duration Tracker
        =====================
        
        This module adds manual call duration tracking functionality to CRM leads:
        
        * Start/Stop call timer buttons in lead form view
        * Automatic calculation of call duration
        * Call logs with start time, end time, and duration
        * Smart button to view call history
        * Integration with existing CRM workflow
        
        Features:
        ---------
        * Manual timer control for accurate call tracking
        * Comprehensive call log history
        * Real-time duration calculation
        * Easy access via smart buttons
        * Proper access controls
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'crm', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/call_log_views.xml',
        'views/crm_lead_views.xml',
        'wizards/call_timer_wizard_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'call_duration_tracker/static/src/js/call_timer_widget.js',
            'call_duration_tracker/static/src/css/call_timer.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}