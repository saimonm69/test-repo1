# Deklaracja / utworzenie funkcji
def nazwa_funkcji(imie):
    """To jest dokumentacja funkcji.
    Aby jej użyć......
    """
    return f"Witaj {imie}"

# Wywołanie 1
powitanie1 = nazwa_funkcji("Anna")
# Wywołanie 2
powitanie2 = nazwa_funkcji("John")

# print(powitanie1)
# print(powitanie2)


def dodawanie(a,b):
    wynik = a + b
    return wynik

d1 = dodawanie(2,3)
d2 = dodawanie(4,5)

print(d1)
print(d2)