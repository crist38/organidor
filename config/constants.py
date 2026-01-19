
# Precios Base
BASE_PRICE = 60000
OPERABLE_SURCHARGE = 6590 # Recargo por hoja no fija

# Precios por Tipo de Apertura
OPENING_PRICES = {
    'fixed': 0,
    'proyectante': 30000,
    'abatible': 34000,
    'corredera': 25000,
    'door_right': 45000,
    'door_left': 45000,
    'open_right': 34000,
    'open_left': 34000,
    'door_fixed': 65000,
    'shower_door': 55000,
}

# Nombres Legibles
OPENING_NAMES = {
    'fixed': 'Fijo',
    'proyectante': 'Proyectante',
    'abatible': 'Abatible',
    'corredera': 'Corredera',
    'door_right': 'Puerta (Ap. Derecha)',
    'door_left': 'Puerta (Ap. Izquierda)',
    'open_right': 'Practicable Derecha',
    'open_left': 'Practicable Izquierda',
    'door_fixed': 'Puerta + Fijos',
    'shower_door': 'Shower Door',
}

# Precios Color
COLOR_PRICES = {
    'white': 26000,
    'golden_oak': 35000,
    'black': 30000,
    'walnut': 33000,
    'matte': 20000,
    'titanium': 28000,
}

# Precios Línea (Overrides opening price behavior in some contexts)
LINE_PRICES = {
    'al_5000': 35000,
    'al_20': 55000,
    'al_25': 75000,
    'al_32': 29000,
    'al_42': 40000,
    'am_35': 45000,
}

# Vidrios (Precios aproximados o referencias)
GLASS_PRICES = {
    'simple': 8200,   # Standard incoloro reference
    'doble': 35000,   # Termopanel genérico
    'triple': 45000,
    'inc.4': 9500,
    'inc.5': 12500,
    'inc.6': 18000,
}

# Accesorios
ACCESSORY_PRICES = {
    'palillaje': 3000,
    'mosquitero': 50000,
    'cremona': 19000,
    'zocalo': 14000,
}
