def silnia(n):
    if n == 1:
        return 1
    else:
        return n * silnia(n - 1)
liczba = int(input("Podaj liczbę do silni: "))
wynik = silnia(liczba)
print("Silnia z liczby", liczba, "to", wynik)

def suma_cyfr_liczby(liczba):
    if liczba < 10:
        return liczba
    return liczba % 10 + suma_cyfr_liczby(liczba // 10)
liczba2 = int(input("Podaj liczbę do policzenia sumy cyfr: "))
wynik2 = suma_cyfr_liczby(liczba2)
print("Suma cyfr", liczba2, "to", wynik2)

def potega_liczb(a, b):
    if b == 0:
        return 1
    return a * potega_liczb(a, b - 1)
liczbaA = int(input("Podaj liczbę a: "))
liczbaB = int(input("Podaj liczbę b: "))
wynik3 = potega_liczb(liczbaA, liczbaB)
print("Potęga liczb", liczbaA, "i", liczbaB, "to", wynik3)

def odwrotny_string(napis):
    if napis == "":
        return ""
    return napis[-1] + odwrotny_string(napis[:-1])

napis1 = input("Podaj napis: ")
wynik4 = odwrotny_string(napis1)
print("Odwrócony napis", napis1, "to", wynik4)

def ciag_fibonacciego(n):
    if n == 1 or n == 2:
        return 1
    return ciag_fibonacciego(n - 1) + ciag_fibonacciego(n - 2)

liczba3 = int(input("Podaj liczbę do ciągu: "))
wynik5 = ciag_fibonacciego(liczba3)
print("Ciąg fibonacciego z liczby", liczba3, "to", wynik5)

def podciag_napisu(napis):
    if len(napis) == 1:
        return napis
    zapas = napis
    dlugosc = len(zapas)
    for i in range(dlugosc, 0, -1):
        print(zapas[0:i])
    return podciag_napisu(napis[:-1])

