# es gibt 52 Karten da 4 Farben (Herz, Karo, Pik, Kreuz)
# und 13 Symbole (2-10, Bube, Dame, König, Ass)  4 * 13 = 52

import random

farben = ["Herz", "Karo", "Pik", "Kreuz"]
symbole = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
           "Bube", "Dame", "König", "Ass"]

anzahlFarben = len(farben)  # 4
anzahlSymbole = len(symbole)    # 13
anzahlKarten = anzahlFarben * anzahlSymbole   # 52

# jede Karte ist eine Zahl von 0 bis 51
deck = []
for n in range(anzahlKarten):
    deck.append(n)


# Farbe und Symbol aus Kartennummer ausrechnen
def farbeVon(karte):
    return karte // anzahlSymbole # Floor Division: 0 bis 3


def symbolVon(karte):
    return karte % anzahlSymbole    # Modulo (Rest): 0 bis 12


def kartenName(karte):
    return farben[farbeVon(karte)] + " " + symbole[symbolVon(karte)]


# gezogene Karte wird mit der letzten noch nicht gezogenen stelle getauscht
def kartenZiehen(anzahl):
    hand = []
    letzterIndex = anzahlKarten - 1     # am Anfang 51

    for ziehen in range(anzahl):
        index = random.randint(0, letzterIndex)

        gezogeneKarte = deck[index]
        hand.append(gezogeneKarte)

        deck[index] = deck[letzterIndex]
        deck[letzterIndex] = gezogeneKarte

        letzterIndex = letzterIndex - 1

    return hand





# Ergebnis Liste mit 13 Stellen Stelle 0=Anzahl der 2er
def symboleZählen(hand):
    zähler = []
    for i in range(anzahlSymbole):
        zähler.append(0)

    for karte in hand:
        zähler[symbolVon(karte)] = zähler[symbolVon(karte)] + 1

    return zähler


#Liste mit 4 Stellen (den farben)
def farbenZählen(hand):
    zähler = []
    for i in range(anzahlFarben):
        zähler.append(0)

    for karte in hand:
        zähler[farbeVon(karte)] = zähler[farbeVon(karte)] + 1

    return zähler


# wie viele Symbole kommen genau anzahl mal vor
def anzahlGleiche(hand, anzahl):
    zähler = symboleZählen(hand)
    ergebnis = 0
    for i in zähler:
        if i == anzahl:
            ergebnis = ergebnis + 1
    return ergebnis


def istPaar(hand):
    return anzahlGleiche(hand, 2) == 1 and anzahlGleiche(hand, 3) == 0


def istZweiPaare(hand):
    return anzahlGleiche(hand, 2) == 2


def istDrilling(hand):
    return anzahlGleiche(hand, 3) == 1 and anzahlGleiche(hand, 2) == 0


def istFullHouse(hand):
    return anzahlGleiche(hand, 3) == 1 and anzahlGleiche(hand, 2) == 1


def istPoker(hand):
    return anzahlGleiche(hand, 4) == 1


# alle 5 Karten haben dieselbe Farbe
def istFlush(hand):
    zähler = farbenZählen(hand)
    for i in zähler:
        if i == 5:
            return True
    return False


# 5 aufeinanderfolgende symbole jedes genau einmal
def istStraße(hand):
    zähler = symboleZählen(hand)

    # (Stellen 12, 0, 1, 2, 3) 12 wegen Ass
    if (zähler[12] == 1 and zähler[0] == 1 and zähler[1] == 1
            and zähler[2] == 1 and zähler[3] == 1):
        return True

    # normale Straße beginnt von Stelle 0-8
    for start in range(9):
        gefunden = 0
        for i in range(start, start + 5):
            if zähler[i] == 1:
                gefunden = gefunden + 1
        if gefunden == 5:
            return True

    return False


def istStraightFlush(hand):
    return istStraße(hand) and istFlush(hand)


def istRoyalFlush(hand):
    zähler = symboleZählen(hand)
    return istStraightFlush(hand) and zähler[8] == 1 and zähler[12] == 1


# von der höchsten zur niedrigsten Kombination damit nicht bei flush beendet wird sollte es royal flush sein.
def kombination(hand):
    if istRoyalFlush(hand):
        return "Royal Flush"
    elif istStraightFlush(hand):
        return "Straight Flush"
    elif istPoker(hand):
        return "Poker"
    elif istFullHouse(hand):
        return "Full House"
    elif istFlush(hand):
        return "Flush"
    elif istStraße(hand):
        return "Straße"
    elif istDrilling(hand):
        return "Drilling"
    elif istZweiPaare(hand):
        return "Zwei Paare"
    elif istPaar(hand):
        return "Paar"
    else:
        return "Höchste Karte"






hand = kartenZiehen(5)
print("gezogene Karten:")
for karte in hand:
    print(kartenName(karte))
print("Kombination:", kombination(hand))
print()


namen = ["Royal Flush", "Straight Flush", "Poker", "Full House", "Flush",
         "Straße", "Drilling", "Zwei Paare", "Paar", "Höchste Karte"]

stat = {}
for name in namen:
    stat[name] = 0

anzahlSpiele = 100000

for spiel in range(anzahlSpiele):
    hand = kartenZiehen(5)
    ergebnis = kombination(hand)
    stat[ergebnis] = stat[ergebnis] + 1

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

print("Ergebnis nach", anzahlSpiele, "Spielen:")
for name in namen:
    prozent = stat[name] / anzahlSpiele * 100
    prozent = round(prozent, 4) 
    print(name, ":", stat[name], "mal=", prozent, "%", "(Richtig:", richtig[name], "%)")
