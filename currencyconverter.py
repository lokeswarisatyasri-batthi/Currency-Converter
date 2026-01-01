import requests

print("Currency Converter")

try:
    base_currency = input("Enter base currency (e.g., USD, INR, EUR): ").upper()
    target_currency = input("Enter target currency (e.g., USD, INR, EUR): ").upper()
    amount = float(input("Enter amount to convert: "))

    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    response = requests.get(url)

    if response.status_code != 200:
        print("Unable to fetch exchange rates. Please try again.")
    else:
        data = response.json()
        rates = data["rates"]

        if target_currency not in rates:
            print("Invalid target currency.")
        else:
            rate = rates[target_currency]
            converted_amount = amount * rate

            print("\nConversion Result:")
            print(f"{amount} {base_currency} = {converted_amount:.2f} {target_currency}")

except ValueError:
    print("Please enter a valid numeric amount.")

except requests.exceptions.RequestException:
    print("Network error. Please check your internet connection.")

except Exception as e:
    print("An unexpected error occurred:", e)

