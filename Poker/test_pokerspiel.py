# pytest findet automatisch Dateien test_name.py und darin funktionen die mit test beginnen

from Pokerspiel import farbeVon, symbolVon, kartenZiehen, kombination

anzahlFarben = 4
anzahlSymbole = 13
handGröße = 5


# Kartennummer aus Farbe 0-3 & Symbol 0-12
def karte(farbe: int, symbol: int) -> int:
    return farbe * anzahlSymbole + symbol
# karte(0, 12) = 0*13+12 = Herz Ass


def test_farbeVon():
    # assert ... muss true sein
    assert farbeVon(0, anzahlSymbole) == 0  # Herz 2
    assert farbeVon(27, anzahlSymbole) == 2 # Pik 3
    assert farbeVon(51, anzahlSymbole) == 3 # Kreuz Ass

def test_symbolVon():
    assert symbolVon(0, anzahlSymbole) == 0 # 2
    assert symbolVon(27, anzahlSymbole) == 1    # 3
    assert symbolVon(51, anzahlSymbole) == 12   # Ass



def test_kartenZiehen():
    deck = []
    for n in range(anzahlFarben * anzahlSymbole):
        deck.append(n)
    hand = kartenZiehen(deck, handGröße)
    assert len(hand) == handGröße
    # keine karte doppelt
    for i in range(len(hand)):
        for j in range(i + 1, len(hand)):
            assert hand[i] != hand[j]


# 0=herz, 8-12 ist 10 bis Ass
def test_royal_flush():
    hand = [karte(0, 8), karte(0, 9), karte(0, 10), karte(0, 11), karte(0, 12)]
    assert kombination(hand, anzahlFarben, anzahlSymbole, handGröße) == "Royal Flush"



# 6er paar
def test_paar():
    hand = [karte(0, 4), karte(1, 4), karte(2, 7), karte(3, 8), karte(0, 9)]
    assert kombination(hand, anzahlFarben, anzahlSymbole, handGröße) == "Paar"


#python3 -m pytest