
def get_pauta_al25_corredera_2h(width, height):
    """
    Pauta de corte para AL-25 Corredera 2 Hojas.
    Portado de getPautaAL25_Corredera2H
    """
    X = width
    Y = height
    
    perfiles = [
        {'codigo': '2501', 'nombre': 'Riel Superior', 'cantidad': 1, 'largo': X - 16, 'formula': 'X - 16'},
        {'codigo': '2502', 'nombre': 'Riel Inferior', 'cantidad': 1, 'largo': X - 16, 'formula': 'X - 16'},
        {'codigo': '2509', 'nombre': 'Jamba',        'cantidad': 2, 'largo': Y,      'formula': 'Y'},
        {'codigo': '2504', 'nombre': 'Cabezal',      'cantidad': 2, 'largo': X / 2,  'formula': 'X / 2'},
        {'codigo': '2505', 'nombre': 'Zócalo',       'cantidad': 2, 'largo': X / 2,  'formula': 'X / 2'},
        {'codigo': '2507', 'nombre': 'Traslapo',     'cantidad': 2, 'largo': Y - 35, 'formula': 'Y - 35'},
        {'codigo': '2510', 'nombre': 'Pierna',       'cantidad': 2, 'largo': Y - 35, 'formula': 'Y - 35'},
    ]

    vidrios = {
        'cantidad': 2,
        'ancho': X / 2 - 62,
        'alto': Y - 127,
        'formulaAncho': 'X / 2 - 62',
        'formulaAlto': 'Y - 127',
    }

    quincalleria = [
        {'nombre': 'Carro AL - 25', 'cantidad': 4, 'unidad': 'Pz'},
        {'nombre': 'Guía Interior AL - 25', 'cantidad': 4, 'unidad': 'Pz'},
        {'nombre': 'Pestillo HT E - 25', 'cantidad': 2, 'unidad': 'Pz'},
        {'nombre': 'Felpa 7 x 6', 'cantidad': (4 * X + 6 * Y) / 1000, 'unidad': 'Mt'},
        {'nombre': 'Burlete DVP 329/305', 'cantidad': (2 * X + 4 * Y) / 1000, 'unidad': 'Mt'},
        {'nombre': 'Tor. RL Binding 8 x 3/4"', 'cantidad': 16, 'unidad': 'Pz'},
    ]

    return {
        'perfiles': perfiles,
        'vidrios': vidrios,
        'quincalleria': quincalleria,
        'width': X,
        'height': Y
    }

def get_pauta_al42_proyectante(width, height):
    """
    Pauta de corte para AL-42 Proyectante.
    Portado de getPautaAL42_Proyectante
    """
    X = width
    Y = height

    perfiles = [
        {'codigo': '4201', 'nombre': 'Marco Superior', 'cantidad': 1, 'largo': X, 'formula': 'X'},
        {'codigo': '4231', 'nombre': 'Marco Inferior (Cámara)', 'cantidad': 1, 'largo': X + 40, 'formula': 'X + 40'},
        {'codigo': '4201', 'nombre': 'Marco Lateral', 'cantidad': 2, 'largo': Y - 20, 'formula': 'Y - 20'},
        {'codigo': '4202', 'nombre': 'Hoja Horizontal', 'cantidad': 2, 'largo': X - 18, 'formula': 'X - 18'},
        {'codigo': '4202', 'nombre': 'Hoja Vertical', 'cantidad': 2, 'largo': Y - 38, 'formula': 'Y - 38'},
        {'codigo': '4229', 'nombre': 'Junquillo Horizontal', 'cantidad': 2, 'largo': X - 90, 'formula': 'X - 90'},
        {'codigo': '4229', 'nombre': 'Junquillo Vertical', 'cantidad': 2, 'largo': Y - 110, 'formula': 'Y - 110'},
    ]

    vidrios = {
        'cantidad': 1,
        'ancho': X - 93,
        'alto': Y - 113,
        'formulaAncho': 'X - 93',
        'formulaAlto': 'Y - 113'
    }

    quincalleria = [
        {'nombre': 'Escuadra Anodal 42', 'cantidad': 8, 'unidad': 'Pz'},
        {'nombre': 'Brazo Proyectante', 'cantidad': 1, 'unidad': 'Pr'},
        {'nombre': 'Manilla Udinese 735', 'cantidad': 1, 'unidad': 'Pz'},
        {'nombre': 'Burlete DVP Base y Cuña', 'cantidad': (2 * X + 2 * Y) / 1000, 'unidad': 'Mt'},
        {'nombre': 'Burlete DVP DC 142', 'cantidad': (4 * X + 4 * Y) / 1000, 'unidad': 'Mt'},
    ]

    return {
        'perfiles': perfiles,
        'vidrios': vidrios,
        'quincalleria': quincalleria,
        'width': X,
        'height': Y
    }

# Mapper for easy access
def get_pauta_al25_fija(width, height):
    """
    Pauta de corte para AL-25 Fija (Simulada/Generic).
    """
    X = width
    Y = height
    
    # Assumption for AL-25 Fixed: Simple Marco Frame
    perfiles = [
        {'codigo': '2501', 'nombre': 'Riel/Marco Superior', 'cantidad': 1, 'largo': X, 'formula': 'X'},
        {'codigo': '2502', 'nombre': 'Riel/Marco Inferior', 'cantidad': 1, 'largo': X, 'formula': 'X'},
        {'codigo': '2509', 'nombre': 'Jamba Lateral',      'cantidad': 2, 'largo': Y, 'formula': 'Y'},
    ]

    # Glass: Frame area minus some clearance (approx -30mm)
    vidrios = {
        'cantidad': 1,
        'ancho': X - 30,
        'alto': Y - 30,
        'formulaAncho': 'X - 30',
        'formulaAlto': 'Y - 30',
    }

    quincalleria = [
        {'nombre': 'Tornillos Armado', 'cantidad': 8, 'unidad': 'Pz'},
        {'nombre': 'Burlete', 'cantidad': (2 * X + 2 * Y) / 1000, 'unidad': 'Mt'},
    ]

    return {
        'perfiles': perfiles,
        'vidrios': vidrios,
        'quincalleria': quincalleria,
        'width': X,
        'height': Y
    }

# Mapper for easy access
PAUTAS = {
    'al_25': {
        'corredera': get_pauta_al25_corredera_2h,
        'fija': get_pauta_al25_fija,
    },
    'al_42': {
        'proyectante': get_pauta_al42_proyectante
    }
}

def get_cut_list(line, type_key, width, height):
    """
    Returns the cut list (pauta) for the given configuration.
    Returns an empty dict if no specific pauta is found.
    """
    if line in PAUTAS and type_key in PAUTAS[line]:
        return PAUTAS[line][type_key](width, height)
    return {}
