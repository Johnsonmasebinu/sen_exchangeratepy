import urllib.request
import json
from datetime import datetime

def get_exchange_rates(base_currency="USD"):
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    
    try:
        print(f"Fetching latest exchange rates for {base_currency}...")
        with urllib.request.urlopen(url) as response:
            if response.status == 200:
                data = json.loads(response.read().decode())
                return data
            else:
                print(f"Error: Received status code {response.status}")
                return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def display_rates(data):
    if not data:
        return

    base = data.get('base', 'N/A')
    date = data.get('date', 'N/A')
    rates = data.get('rates', {})

    print("\n" + "="*50)
    print(f" CURRENCY EXCHANGE RATES (Base: {base})")
    print(f" Date: {date}")
    print(f" Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)
    
    # Sort rates by currency code
    sorted_rates = sorted(rates.items())
    
    print(f"{'Currency':<15} | {'Rate':<15}")
    print("-" * 32)
    
    for currency, rate in sorted_rates:
        print(f"{currency:<15} | {rate:<15.4f}")
    
    print("="*50)
    print(f"Total currencies found: {len(rates)}")

if __name__ == "__main__":
    # You can change 'USD' to any other valid currency code like 'EUR', 'GBP', etc.
    rates_data = get_exchange_rates("USD")
    display_rates(rates_data)
