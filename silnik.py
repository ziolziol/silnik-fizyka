import json

def wczytaj_planety():
    try:
        with open("planety.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("Nie znaleziono pliku .json")
        return []
    return data

def znajdz_planete(nazwa):
    data = wczytaj_planety()
    for planeta in data:
        if nazwa.lower() == planeta["nazwa"].lower():
            return planeta["nazwa"], planeta["g"] 
    return None

def symuluj_spadek(g, wysokosc):
    v = 0
    t = 0 
    dt = 0.001
    while wysokosc > 0:
        v = v + g * dt
        wysokosc = wysokosc - v * dt
        t = t + dt
    return t, v

def porownaj(wysokosc):
    data = wczytaj_planety()
    wynik = []
    for i in data:
        czas = symuluj_spadek(i["g"], wysokosc)[0]
        wynik.append((czas, i["nazwa"]))
    return sorted(wynik)

def symuluj_odbicia(g, wysokosc, ile, sprezystosc = 0.8):
    v = 0
    dt = 0.001
    szczyt = wysokosc
    szczyty = []
    while len(szczyty) < ile:
        v = v + g * dt
        wysokosc = wysokosc - v * dt
        if wysokosc > szczyt:
            szczyt = wysokosc
        if wysokosc <= 0:
            szczyty.append(szczyt)
            szczyt = 0
            wysokosc = 0
            v = v * -sprezystosc
    return szczyty

def symuluj_rzut(g, vx, vy):
    x = 0
    y = 0
    dt = 0.01
    punkty = [(0, 0)]
    while True:
        vy = vy - g * dt
        x = x + vx * dt
        y = y + vy * dt
        punkty.append((x, y))
        if y <= 0:
            break
    return punkty
    
