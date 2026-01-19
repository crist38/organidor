from logic.cut_list import get_cut_list

def test_fixed():
    print("Testing AL-25 Fixed...")
    pauta = get_cut_list('al_25', 'fija', 1000, 1000)
    
    if not pauta:
        print("FAIL: No pauta returned")
        return

    print("Perfiles:")
    for p in pauta['perfiles']:
        print(f" - {p['nombre']}: {p['largo']}mm")
    
    print("Vidrios:")
    print(pauta['vidrios'])

if __name__ == "__main__":
    test_fixed()
