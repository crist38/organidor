from logic.pricing import calculate_window_price
from logic.cut_list import get_pauta_al25_corredera_2h
from config.constants import BASE_PRICE

def test_logic():
    print("Testing Pricing Logic...")
    # 1000x1000 AL-25 Corredera 2 Hojas
    price = calculate_window_price(
        width=1000,
        height=1000,
        type_key='corredera',
        sash_count=2,
        line='al_25',
        material_color='white',
        glass_type='inc.4',
        accessories=[]
    )
    print(f"Price (1000x1000 AL-25): {price}")
    # Expected: 75000 (Line) + 6590*2 (Operable) + 26000 (Color) + Glass (4mm ~9500*1m2) + Base(60000)
    # Note: Logic implementation adds BASE_PRICE (60k).
    # Line price (75k) might override type price if logic uses it.
    
    print("Testing Cut List Logic...")
    pauta = get_pauta_al25_corredera_2h(1000, 1000)
    print("Pauta generated with " + str(len(pauta['perfiles'])) + " profiles.")

if __name__ == "__main__":
    test_logic()
    print("Test Complete.")
