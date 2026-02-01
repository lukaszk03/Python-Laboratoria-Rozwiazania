# zadanie8_kursy_walut.py
import requests

def pobierz_cene_euro():
    response = requests.get("http://api.nbp.pl/api/exchangerates/rates/a/eur/")
    dane = response.json()
    return dane['rates'][0]['mid']