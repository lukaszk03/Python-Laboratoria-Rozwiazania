# cwiczenie11_main_pakiet.py
from narzedzia_firmowe.pomiar import mierz_czas
from narzedzia_firmowe.formatowanie import na_wielkie
import time

@mierz_czas
def proces():
    tekst = na_wielkie("start procesu")
    print(tekst)
    time.sleep(1)

proces()