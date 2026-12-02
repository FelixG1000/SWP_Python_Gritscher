# es gibt 52 Karten da 4 Farben (Herz, Karo, Pik, Kreuz)
# und 13 Symbole (2-10, Bube, Dame, König, Ass)  4 * 13 = 52

import random


# Farbe und Symbol aus Kartennummer ausrechnen
def farbeVon(karte: int, anzahlSymbole: int) -> int:
    return karte // anzahlSymbole   # # Floor Division: 0 bis 3


def symbolVon(karte: int, anzahlSymbole: int) -> int:
    return karte % anzahlSymbole    # Modulo (Rest): 0 bis 12


def kartenName(karte: int, farben: list, symbole: list) -> str:
    farbe = farbeVon(karte, len(symbole))
    symbol = symbolVon(karte, len(symbole))
    return farben[farbe] + " " + symbole[symbol]


# gezogene Karte wird mit der letzten noch nicht gezogenen stelle getauscht
def kartenZiehen(deck: list, anzahl: int) -> list:
    hand = []
    letzterIndex = len(deck) - 1     # Anfang 51

    for ziehen in range(anzahl):
        index = random.randint(0, letzterIndex)

        gezogeneKarte = deck[index]
        hand.append(gezogeneKarte)

        deck[index] = deck[letzterIndex]
        deck[letzterIndex] = gezogeneKarte

        letzterIndex = letzterIndex - 1

    return hand


# Ergebnis Liste mit 13 Stellen Stelle 0=Anzahl der 2er
def symboleZählen(hand: list, anzahlSymbole: int) -> list:
    zähler = []
    for i in range(anzahlSymbole):
        zähler.append(0)

    for karte in hand:
        symbol = symbolVon(karte, anzahlSymbole)
        zähler[symbol] = zähler[symbol] + 1

    return zähler


#Liste mit 4 Stellen den farben)
def farbenZählen(hand: list, anzahlFarben: int, anzahlSymbole: int) -> list:
    zähler = []
    for i in range(anzahlFarben):
        zähler.append(0)

    for karte in hand:
        farbe = farbeVon(karte, anzahlSymbole)
        zähler[farbe] = zähler[farbe] + 1

    return zähler


# wie viele Symbole kommen genau anzahl mal vor
def anzahlGleiche(hand: list, anzahl: int, anzahlSymbole: int) -> int:
    zähler = symboleZählen(hand, anzahlSymbole)
    ergebnis = 0
    for i in zähler:
        if i == anzahl:
            ergebnis = ergebnis + 1
    return ergebnis



#von höchster zu niedrigster kombination
# 5 aufeinanderfolgende symbole, höchste Karte ist das Ass
def istRoyalFlush(hand: list, anzahlFarben: int, anzahlSymbole: int, handGröße: int) -> bool:
    zähler = symboleZählen(hand, anzahlSymbole)
    ass = anzahlSymbole - 1
    niedrigste = anzahlSymbole - handGröße   # Stelle der 10 (13-5=8.stelle)
    return (istStraightFlush(hand, anzahlFarben, anzahlSymbole, handGröße) and zähler[niedrigste] == 1 and zähler[ass] == 1)


def istStraightFlush(hand: list, anzahlFarben: int, anzahlSymbole: int, handGröße: int) -> bool:
    return (istStraße(hand, anzahlSymbole, handGröße) and istFlush(hand, anzahlFarben, anzahlSymbole, handGröße))


def istPoker(hand: list, anzahlSymbole: int) -> bool:
    return anzahlGleiche(hand, 4, anzahlSymbole) == 1


# Drilling und Paar gleichzeitig
#  hier braucht es die Bedinung noch, sonst wäre jeder drilling ein Full House
def istFullHouse(hand: list, anzahlSymbole: int) -> bool:
    return (anzahlGleiche(hand, 3, anzahlSymbole) == 1 and anzahlGleiche(hand, 2, anzahlSymbole) == 1)


# alle Karten der Hand haben dieselbe Farbe
def istFlush(hand: list, anzahlFarben: int, anzahlSymbole: int, handGröße: int) -> bool:
    zähler = farbenZählen(hand, anzahlFarben, anzahlSymbole)
    for i in zähler:
        if i == handGröße:
            return True
    return False


# handGröße (5) aufeinanderfolgende symbole jedes genau einmal
def istStraße(hand: list, anzahlSymbole: int, handGröße: int) -> bool:
    zähler = symboleZählen(hand, anzahlSymbole)
    ass = anzahlSymbole - 1 #also 13-1=12 (Ass)

    # Ass zählt auch als niedrigste Karte ass, 2, 3, 4, 5
    gefunden = 0
    if zähler[ass] == 1:
        gefunden = 1
        for i in range(handGröße - 1):  #nur noch stellen 0, 1, 2, 3
            if zähler[i] == 1:
                gefunden = gefunden + 1
    if gefunden == handGröße:
        return True

    # normale Straße beginnt von Stelle 0-8 (anzahlSymbole - handGröße)
    for start in range(anzahlSymbole - handGröße + 1):
        gefunden = 0
        for i in range(start, start + handGröße):
            if zähler[i] == 1:
                gefunden = gefunden + 1
        if gefunden == handGröße:
            return True

    return False


# full house vorher ausgeschlossen
def istDrilling(hand: list, anzahlSymbole: int) -> bool:
    return anzahlGleiche(hand, 3, anzahlSymbole) == 1


def istZweiPaare(hand: list, anzahlSymbole: int) -> bool:
    return anzahlGleiche(hand, 2, anzahlSymbole) == 2


# full house und 2 paare vorher ausgeschlossen
def istPaar(hand: list, anzahlSymbole: int) -> bool:
    return anzahlGleiche(hand, 2, anzahlSymbole) == 1


# von der höchsten zur niedrigsten Kombination damit nicht bei flush beendet wird sollte es royal flush sein
def kombination(hand: list, anzahlFarben: int, anzahlSymbole: int, handGröße: int) -> str:
    if istRoyalFlush(hand, anzahlFarben, anzahlSymbole, handGröße):
        return "Royal Flush"
    elif istStraightFlush(hand, anzahlFarben, anzahlSymbole, handGröße):
        return "Straight Flush"
    elif istPoker(hand, anzahlSymbole):
        return "Poker"
    elif istFullHouse(hand, anzahlSymbole):
        return "Full House"
    elif istFlush(hand, anzahlFarben, anzahlSymbole, handGröße):
        return "Flush"
    elif istStraße(hand, anzahlSymbole, handGröße):
        return "Straße"
    elif istDrilling(hand, anzahlSymbole):
        return "Drilling"
    elif istZweiPaare(hand, anzahlSymbole):
        return "Zwei Paare"
    elif istPaar(hand, anzahlSymbole):
        return "Paar"
    else:
        return "Höchste Karte"


def main() -> None:
    farben = ["Herz", "Karo", "Pik", "Kreuz"]
    symbole = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass"]

    anzahlFarben = len(farben)
    anzahlSymbole = len(symbole)
    anzahlKarten = anzahlFarben * anzahlSymbole # 52
    handGröße = 5   # Karten pro Hand

    # jede karte ist eine Zahl von 0 bis 51
    deck = []
    for n in range(anzahlKarten):
        deck.append(n)

    hand = kartenZiehen(deck, handGröße)
    print("gezogene Karten:")
    for karte in hand:
        print(kartenName(karte, farben, symbole))
    print("Kombination:", kombination(hand, anzahlFarben, anzahlSymbole, handGröße))
    print()



    namen = ["Royal Flush", "Straight Flush", "Poker", "Full House", "Flush", "Straße", "Drilling", "Zwei Paare", "Paar", "Höchste Karte"]


    stat = {}
    for name in namen:
        stat[name] = 0


    print("Wie oft soll gespielt werden?")
    eingabe = input()



    try:
        anzahlSpiele = int(eingabe) #parsen da sonst string
    except ValueError:
        print("Keine gültige Zahl eingegeben.")
        return   # main() beenden

    for spiel in range(anzahlSpiele):
        hand = kartenZiehen(deck, handGröße)
        ergebnis = kombination(hand, anzahlFarben, anzahlSymbole, handGröße)
        stat[ergebnis] = stat[ergebnis] + 1


    # externe datei (eventuell)
    # reale Anteile in Prozent
    richtig = {}
    richtig["Royal Flush"] = 0.000154
    richtig["Straight Flush"] = 0.00139
    richtig["Poker"] = 0.0240
    richtig["Full House"] = 0.144
    richtig["Flush"] = 0.197
    richtig["Straße"] = 0.392
    richtig["Drilling"] = 2.11
    richtig["Zwei Paare"] = 4.75
    richtig["Paar"] = 42.26
    richtig["Höchste Karte"] = 50.12

    # Ternärer operator dict
    wort = {True: "Spiel", False: "Spielen"}[anzahlSpiele == 1]
    print(f"Ergebnisse nach {anzahlSpiele} {wort}:")
    for name in namen:
        prozent = stat[name] / anzahlSpiele * 100
        print(f"{name}: {stat[name]} mal = {prozent:.2f} % ," f"(Richtig: {richtig[name]} %)")


if __name__ == "__main__":
    main()
