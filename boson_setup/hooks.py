import logging
from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

def post_init_hook(env):
    """
    Se ejecuta automáticamente cuando el módulo se instala.
    Aplica todas las configuraciones iniciales.
    """
    _logger.info("=== Boson Setup: Iniciando configuración automática ===")

    # 1. Configuraciones de Ventas
    _logger.info("Configurando módulo de Ventas...")
    env['res.config.settings'].create({
        'group_sale_pricelist': True,          # Activar listas de precio
        'group_discount_per_so_line': True,    # Descuentos por línea
        'group_sale_delivery_address': True,   # Dirección de entrega
    }).execute()

    # 2. Configuraciones de Punto de Venta
    _logger.info("Configurando Punto de Venta...")
    pos_config = env['pos.config'].search([], limit=1)
    if not pos_config:
        pos_config = env['pos.config'].create({
            'name': 'Tienda Principal',
            'iface_tax_included': 'total',     # Precio con impuesto incluido
            'iface_tipamount': 0,
        })
        _logger.info("Punto de Venta 'Tienda Principal' creado")
    else:
        _logger.info("Ya existe un Punto de Venta, omitiendo creación")

    # 3. Moneda (ejemplo: COP o USD según tu caso)
    _logger.info("Verificando moneda...")
    usd = env['res.currency'].search([('name', '=', 'USD')], limit=1)
    if usd:
        env.company.currency_id = usd

    _logger.info("=== Boson Setup: Configuración completada ===")
