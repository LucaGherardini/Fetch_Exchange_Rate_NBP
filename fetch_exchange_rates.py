import requests 
import json
from tkinter import Tk
from datetime import datetime, timedelta

r = Tk()
r.withdraw()

while True:
    url = "https://api.nbp.pl/api/exchangerates/rates/a/{}/{}-{}-{}/?format=json"
    currencies = ['EUR', 'USD', 'AUD']
    chosen_currency = None
    while chosen_currency is None:
        try:
            currency_input = input("0. EUR; 1. USD; 2. AUD; [EMPTY] Other: ")
            if currency_input == '':
                chosen_currency = input('Try to insert the name of the currency (e.g., EUR, USD, AUD, etc.): ')
            else:
                chosen_currency = currencies[int(currency_input)]
        except Exception as e:
            print(f"Exception while choosing the currency: {e}. Try again.")

    day = None 
    month = None 
    year = None 
    while day is None:
        try:
            day = input("Day (leave it blank to fetch the previous business day's exchange rate): ")
            day = int(day)
        except Exception as e:
            if day == '':
                n = datetime.today() - timedelta(days=1)
                day = n.day
                month = n.month 
                year = n.year
            else:
                print(f"Exception while setting the day: {e}. Try again.")
                day = None

    while month is None:
        try:
            month = input("Month: ")
            month = int(month)
        except Exception as e:
            print(f"Exception while setting the month (mm): {e}. Try again.")
            month = None

    while year is None:
        try:
            year = int(input("Year: "))
            if len(str(year)) < 4 and len(str(year)) != 2:
                    raise Exception("The year should have at least the last 2 numbers! (e.g., 26 in 2026)")
        except Exception as e:
            print(f"Exception while setting the year: {e}. Try again.")

    if len(str(day)) == 1:
        day = f"0{day}"
    if len(str(month)) == 1:
        month = f"0{month}"
    if len(str(year)) == 2:
        year = f"20{year}"

    response = None 
    content = None
    while content is None:
        try:
            filled_url = url.format(chosen_currency, year, month, day)
            print(filled_url)
            response = requests.get(filled_url)
            print(response.text)
            content = json.loads(response.text)
            
        except Exception as e:
            print(f"Exception while getting the request: {e}")
            print(f"Trying to go one day earlier")
            d = datetime(int(year), int(month), int(day)) - timedelta(days=1)
            day = d.day 
            month = d.month 
            year = d.year
            if len(str(day)) == 1:
                day = f"0{day}"
            if len(str(month)) == 1:
                month = f"0{month}"
            if len(str(year)) == 2:
                year = f"20{year}"
            print(day, month, year)
            content = None
    print(f"{content['currency']} on {content['rates'][0]['effectiveDate']}: {content['rates'][0]['mid']}")
    try:
        r.withdraw()
        r.clipboard_clear()
        r.clipboard_append(str(content['rates'][0]['mid']).replace('.', ','))
        r.update()
    except Exception as e:
        print(f"Exception while copying exchange rate into the clipboard: {e}")
        continue 
    print('Exchange rate pasted into the system clipboard')

# 'a': average exchange rate
# https://api.nbp.pl/api/exchangerates/rates/a/eur/2024-09-03/?format=json