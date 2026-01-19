from config.constants import *

def calculate_window_price(
    width: int, 
    height: int, 
    type_key: str, 
    sash_count: int, 
    line: str, 
    material_color: str,
    glass_type: str,
    accessories: list = None,
    sash_types: list = None, # List of types per sash if mixed
    is_bow_window: bool = False,
    is_tube_bow: bool = False
) -> int:
    """
    Calculates the total price of a window based on its configuration.
    Inputs:
        width, height: mm
        type_key: 'fixed', 'corredera', etc.
        sash_count: Number of sashes
        line: 'al_25', 'al_42', etc.
        material_color: 'white', 'matte', 'black', etc.
        glass_type: 'simple', 'doble', 'inc.4', etc.
        accessories: list of strings ['mosquitero', 'palillaje', ...]
    """
    if accessories is None:
        accessories = []

    price = BASE_PRICE

    # --- 1. Sash/Type Pricing ---
    # Helper to get price for a specific sash type
    def get_sash_price(t_key):
        # Specific Line Pricing Logic
        if line and line in LINE_PRICES:
            return LINE_PRICES[line]
        
        # Fallback to general opening type pricing
        return OPENING_PRICES.get(t_key, 0)
    
    # Calculate Base Structure Cost
    if sash_types and len(sash_types) == sash_count:
        # Detailed sash pricing
        for st in sash_types:
            price += get_sash_price(st)
            if st != 'fixed':
                price += OPERABLE_SURCHARGE
    else:
        # Uniform sash pricing
        type_price = get_sash_price(type_key)
        price += type_price * sash_count
        if type_key != 'fixed':
            price += OPERABLE_SURCHARGE * sash_count

    # --- 2. Color Pricing ---
    color_price = COLOR_PRICES.get(material_color, 0)
    price += color_price

    # --- 3. Glass Pricing ---
    area_m2 = (width * height) / 1_000_000
    
    glass_unit_price = GLASS_PRICES.get(glass_type, 10000) # Default replacement
    
    # Special handling references from original code
    if glass_type in ['triple', 'doble', 'simple'] and glass_type not in GLASS_PRICES:
         # Fallback logic if simple types used without specific codes
         if glass_type == 'doble': glass_unit_price = 35000
         elif glass_type == 'triple': glass_unit_price = 45000
         else: glass_unit_price = 8200

    # Logic: usually price * area, but some fixed prices might exist. 
    # Original code: price += glassPrice * area (mostly)
    # Exception: if it was a fixed surcharge? Code said: 
    # if (win.glassType === 'triple' ... and not found) price += glassPrice else price += glassPrice * area
    
    price += glass_unit_price * area_m2

    # --- 4. Accessory Pricing ---
    for acc in accessories:
        acc_price = ACCESSORY_PRICES.get(acc, 0)
        
        if acc == 'palillaje':
            # Simplified Logic: Palillaje logic in original was complex (per sash grid). 
            # Assuming average cost per sash for now if not detailed
            # Original: price += count * sashCount * price
            # We'll assume a standard grid count (e.g. 6 grids) if not specified, 
            # or just add the base accessory price * sash_count
             price += acc_price * sash_count * 4 # Estimation: 4 squares
        else:
             price += acc_price

    # --- 5. Dimensions Surcharges ---
    # Approximate sash width for checking
    avg_sash_width = width / (sash_count if sash_count > 0 else 1)
    
    if avg_sash_width < 500:
        price += 6000
    if avg_sash_width > 1500:
        price += 12000

    # --- 6. Bow Window ---
    if is_bow_window and is_tube_bow:
        price += 35000 * (sash_count - 1)

    return int(round(price))
