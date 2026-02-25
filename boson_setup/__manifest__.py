{
    'name': 'Boson Setup',
    'version': '1.0.0',
    'summary': 'Configuración inicial automática de módulos',
    'author': 'Boson Innovation',
    'depends': [
        'sale_management',
        'point_of_sale',
        'account',
    ],
    'data': [
        'data/setup_data.xml',
    ],
    'installable': True,
    'auto_install': False,
    'post_init_hook': 'post_init_hook',  # se ejecuta al instalar
}
