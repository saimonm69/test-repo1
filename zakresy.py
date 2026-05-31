# ZAKRES GLOBALNY
a = 5
b = 7

# Z zakresu niższego mogę sięgać do wyższego np lokalny -> globalny
# Z zakresu wyższego NIE MOGĘ sięgać do niższego np globalny -> lokalnego
def fn1():
    # ZAKRES LOKALNY 1
    print(a)

# fn1()

# def fn2():
#     wynik = 10 / 7
#
# fn2()
# print(wynik)



# x = "globalny"
#
# def fn3():
#     x = 3
#     def fn4():
#         x = 4
#         print(x)
#     fn4()
#
# fn3()
#
# def fn10(x,y):
#     if y == 0:
#         return "Nie możesz dzielić przez 0"
#
#     if type(x) != int or type(y) != int:
#         return "Musisz podać liczby"
#
#     return x / y
#
# print(fn10(10,0))
# print(fn10("a","b"))

