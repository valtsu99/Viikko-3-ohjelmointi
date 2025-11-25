"""
Ohjelma joka lukee tiedostossa olevat varaustiedot
ja tulostaa ne konsoliin käyttäen funkitoita.
Alla esimerkkitulostus:

Varausnumero: 123
Varaaja: Anna Virtanen
Päivämäärä: 31.10.2025
Aloitusaika: 10.00
Tuntimäärä: 2
Tuntihinta: 19,95 €
Kokonaishinta: 39,90 €
Maksettu: Kyllä
Kohde: Kokoustila A
Puhelin: 0401234567
Sähköposti: anna.virtanen@example.com

"""
from datetime import datetime, time

def hae_varaaja(varaus):
    nimi = varaus[1] if len(varaus) > 1 else ""
    print(f"Varaaja: {nimi}")

def hae_varausnumero(varaus):
    varausnumero = varaus[0] if len(varaus) > 0 else ""
    print(f"Varausnumero: {varausnumero}")

def hae_paiva(varaus):
    paiva = varaus[2] if len(varaus) > 2 else None
    if not paiva:
        print("Päivämäärä: -")
        return
    print(f"Päivämäärä: {paiva.strftime('%d.%m.%Y')}")
    

def hae_aloitusaika(varaus):
    aloitusaika = varaus[3] if len(varaus) > 3 else None  
    if not aloitusaika:
        print("Aloitusaika: -")
        return
    print(f"Aloitusaika: {aloitusaika.strftime('%H.%M')}")

def hae_tuntimaara(varaus):
    tuntimaara = varaus[4] if len(varaus) > 4 else 0  
    print(f"Tuntimäärä: {tuntimaara}")

def hae_tuntihinta(varaus):
    tuntihinta = varaus[5] if len(varaus) > 5 else 0.0  
    
    print(f"Tuntihinta: {format(tuntihinta, '.2f').replace('.', ',')} €")

def laske_kokonaishinta(varaus):
    try:
        tuntimaara = int(varaus[4])
        tuntihinta = float(varaus[5])
        kokonaishinta = tuntimaara * tuntihinta
        print(f"Kokonaishinta: {format(kokonaishinta, '.2f').replace('.', ',')} €")
    except Exception:
        print("Kokonaishinta: -")

def hae_maksettu(varaus):
    maksettu = varaus[6] if len(varaus) > 6 else False  # bool
    print(f"Maksettu: {'Kyllä' if maksettu else 'Ei'}")

def hae_kohde(varaus):
    kohde = varaus[7] if len(varaus) > 7 else ""
    print(f"Kohde: {kohde}")

def hae_puhelin(varaus):
    puhelin = varaus[8] if len(varaus) > 8 else ""
    print(f"Puhelin: {puhelin}")

def hae_sahkoposti(varaus):
    sahkoposti = varaus[9] if len(varaus) > 9 else ""
    print(f"Sähköposti: {sahkoposti}")

def parse_bool(s):
    if s is None:
        return False
    s = str(s).strip().lower()
    return s in ("true", "t", "1", "kyllä", "k", "yes", "y")


def parse_varaus(fields):
    fields = [f.strip().lstrip('\ufeff') for f in fields]

    try:
        varausnumero = int(fields[0])
    except Exception:
        varausnumero = fields[0] if len(fields) > 0 else ""

    nimi = fields[1] if len(fields) > 1 else ""

    paiva = None
    if len(fields) > 2 and fields[2]:
        formats = ("%d.%m.%Y", "%d/%m/%Y", "%Y-%m-%d", "%d.%m.%y")
        for fmt in formats:
            try:
                paiva = datetime.strptime(fields[2], fmt).date()
                break
            except Exception:
                paiva = None

    aloitusaika = None
    if len(fields) > 3 and fields[3]:
        try:
            a = fields[3].replace(':', '.')
            aloitusaika = datetime.strptime(a, "%H.%M").time()
        except Exception:
            aloitusaika = None

    try:
        tuntimaara = int(fields[4]) if len(fields) > 4 and fields[4] else 0
    except Exception:
        tuntimaara = 0

    try:
        h = fields[5].replace(',', '.') if len(fields) > 5 and fields[5] else "0"
        tuntihinta = float(h)
    except Exception:
        tuntihinta = 0.0

    maksettu = parse_bool(fields[6]) if len(fields) > 6 else False
    kohde = fields[7] if len(fields) > 7 else ""
    puhelin = fields[8] if len(fields) > 8 else ""
    sahkoposti = fields[9] if len(fields) > 9 else ""
    return [varausnumero, nimi, paiva, aloitusaika, tuntimaara, tuntihinta, maksettu, kohde, puhelin, sahkoposti]

def main():
    varaukset = "varaukset.txt"

    with open(varaukset, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    if not lines:
        print("Tiedosto tyhjä tai ei löydy rivejä.")
        return

    for line in lines:
        line = line.strip()
        if not line:
            continue
        fields = line.split('|')
        varaus = parse_varaus(fields)

        hae_varausnumero(varaus)
        hae_varaaja(varaus)
        hae_paiva(varaus)
        hae_aloitusaika(varaus)
        hae_tuntimaara(varaus)
        hae_tuntihinta(varaus)
        laske_kokonaishinta(varaus)
        hae_maksettu(varaus)
        hae_kohde(varaus)
        hae_puhelin(varaus)
        hae_sahkoposti(varaus)
        print()

if __name__ == "__main__":
    main()