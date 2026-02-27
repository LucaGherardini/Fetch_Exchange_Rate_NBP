import requests 
import json
from tkinter import Tk

r = Tk()

while True:
    url = "https://api.nbp.pl/api/exchangerates/rates/a/{}/{}-{}-{}/?format=json"
    currencies = ['EUR', 'USD']
    chosen_currency = None
    while chosen_currency is None:
        try:
            chosen_currency = currencies[int(input("0. EUR; 1. USD: "))]
        except Exception as e:
            print(f"Exception while choosing the currency: {e}. Try again.")

    day = None 
    while day is None:
        try:
            day = input("Day: ")
            int(day)
            if len(day) == 1:
                day = f"0{day}"
        except Exception as e:
            print(f"Exception while setting the day: {e}. Try again.")
            day = None

    month = None 
    while month is None:
        try:
            month = input("Month: ")
            int(month)
            if len(month) == 1:
                month = f"0{month}"
        except Exception as e:
            print(f"Exception while setting the month (mm): {e}. Try again.")
            month = None

    year = None 
    while year is None:
        try:
            year = int(input("Year: "))
            if len(str(year)) < 4:
                if len(str(year)) == 2:
                    year = f"20{year}"
                else:
                    raise Exception("The year should have at least the last 2 numbers! (e.g., 26 in 2026)")
        except Exception as e:
            print(f"Exception while setting the year: {e}. Try again.")

    filled_url = url.format(chosen_currency, year, month, day)
    print(filled_url)
    try:
        response = requests.get(filled_url)
    except Exception as e:
        print(f"Exception while getting the request: {e}")
        continue
    try:
        content = json.loads(response.text)
    except Exception as e:
        print(f"Error while converting the response into JSON: {e}.\n{response.text}")
        continue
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