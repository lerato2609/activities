# Offline currency converter
# Update exchange rates here (1 unit of key currency = value in target currency)
exchange_rates = {
    "USD": {"EUR": 0.93, "ZAR": 19.25, "GBP": 0.81},
    "EUR": {"USD": 1.08, "ZAR": 20.7, "GBP": 0.87},
    "ZAR": {"USD": 0.052, "EUR": 0.048, "GBP": 0.042},
    "GBP": {"USD": 1.23, "EUR": 1.15, "ZAR": 23.9},
}

def convert_currency():
    from_currency = input("From currency (e.g., USD): ").upper()
    to_currency = input("To currency (e.g., EUR): ").upper()
    amount = float(input("Amount to convert: "))

    if from_currency in exchange_rates and to_currency in exchange_rates[from_currency]:
        rate = exchange_rates[from_currency][to_currency]
        converted_amount = amount * rate
        print(f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}")
    else:
        print("Conversion rate not available. Please update the rates.")

if __name__ == "__main__":
    convert_currency()