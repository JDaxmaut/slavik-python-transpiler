# pyright: ignore
# ruff: noqa
# type: ignore
# flake8: noqa F401
from slavik import *
from collections import Counter as Считало

class Казначей :
    def __init__(self, запас) :
        self.запас = запас
        self.смутьяны = list()

    def провѣрка(self, кража) :
        try :
            if кража > self.запас :
                raise ValueError("Казна пуста!")
            else :
                self.запас = self.запас - кража
                print("Осталось золота: " + str(self.запас))
        except ValueError as беда :
            print("Ой, бѣда: " + str(беда))
        finally :
            print("Дьякъ закончилъ подсчетъ.")

def начало() :
    золото = int(input("Сколько в казне золота, боярин? "))
    дьяк = Казначей(золото)

    for годъ in range(3) :
        print("Годъ " + str(годъ))
        налогъ = int(input("Сколько украли? "))
        дьяк.провѣрка(налогъ)
        
        if дьяк.запас == 0 :
            print("Всё разворовали!")
            break

начало()

