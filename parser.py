import requests
from config import CBR_URL

def get_rates():

    response = requests.get(CBR_URL)
    data = response.json()

    usd = data["Valute"]["USD"]["Value"]
    eur = data["Valute"]["EUR"]["Value"]
    cny = data["Valute"]["CNY"]["Value"]

    return (
        f"Актуальный курс ЦБ РФ:\n"
        f"🇺🇸 Доллар: {usd:.2f} ₽\n"
        f"🇪🇺 Евро: {eur:.2f} ₽\n"
        f"🇨🇳 Юань: {cny:.2f} ₽"
    )