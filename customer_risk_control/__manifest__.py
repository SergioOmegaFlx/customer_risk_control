# -*- coding: utf-8 -*-
{
    'name': 'Control de Riesgo del Cliente',
    'version': '1.0',
    'category': 'Sales/CRM',
    'summary': 'Professional risk management with auto-blocking, visual alerts and audit trail',
    'description': """
        Customer Risk Control - Professional Risk Management for Odoo 18
        ==================================================================
        
        Protect your business from commercial risk with intelligent automation.
        
        **Key Features:**
        
        * **Risk Level Field (0-100)** - Numeric scoring with automatic color classification
        * **Automatic Validations** - Smart blocking of high-risk sales orders
        * **Visual Alerts** - Color-coded warnings in sales orders (Red/Yellow/Green)
        * **Complete Audit Trail** - Full history of all risk level changes
        * **Email Notifications** - Automatic alerts for critical risk changes
        * **Modern UI/UX** - Professional interface with progress bars and badges
        * **Zero Configuration** - Works immediately after installation
        * **Multi-Language** - English and Spanish included
        
        **Risk Classification:**
        
        * 🔴 High Risk (0-50): Blocks sales order confirmation
        * 🟡 Medium Risk (51-85): Allows with warning message
        * 🟢 Low Risk (86-100): No restrictions
        
        **Perfect For:**
        
        * B2B companies with credit sales
        * Distributors and wholesalers
        * Service companies with long-term projects
        * Any business that needs to control payment risk
        
        **Benefits:**
        
        ✓ Reduce non-payment risk
        ✓ Make informed sales decisions
        ✓ Regulatory compliance with audit trail
        ✓ Improve cash flow management
        ✓ Protect your revenue
        
        **Technical Details:**
        
        * Compatible with Odoo 18 Community & Enterprise
        * Clean code following Odoo best practices
        * Optimized performance
        * Easy to customize and extend
        * Open source (LGPL-3)
        
        **Support:**
        
        Email support included for all customers.
        Documentation and installation guide provided.
        
        Start protecting your business today!
    """,
    'author': 'Sergio Alberto Perez Plata',
    'license': 'LGPL-3',
    'price': 49.00,
    'currency': 'USD',
    'support': 'sp9387570@gmail.com',
    
    'depends': [
        'base',
        'sale_management',
        'contacts',
    ],
    
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_views.xml',
        'views/sale_order_views.xml',
        'views/customer_risk_history_views.xml',
        'data/mail_template_data.xml',
    ],
    
    'assets': {
        'web.assets_backend': [
            'customer_risk_control/static/src/css/risk_level_widget.css',
            'customer_risk_control/static/src/js/risk_level_widget.js',
            'customer_risk_control/static/src/xml/risk_level_widget.xml',
        ],
    },
    
    'images': [
        'static/description/icon.png',
        'static/P1.png',
        'static/P2.png',
        'static/P3.png',
        'static/P4.png',
        'static/P5.png',
        'static/P6.png',
        'static/P7.png',
        'static/P8.png',
    ],
    
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}