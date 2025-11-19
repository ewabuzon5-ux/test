class CurrencyCalculator:
    @staticmethod
    def usd_to_pln(amount_usd: float) -> float:
        
        
        exchange_rate = 4.0  # 1 USD = 4.0 PLN
        return amount_usd * exchange_rate
    
    @staticmethod
    def pln_to_usd(amount_pln: float) -> float:
        
        exchange_rate = 4.0  # 1 USD = 4.0 PLN
        return amount_pln / exchange_rate


print("Converting USD to PLN:")
print(f"100 USD = {CurrencyCalculator.usd_to_pln(100)} PLN")
print(f"50 USD = {CurrencyCalculator.usd_to_pln(50)} PLN")
print(f"250.50 USD = {CurrencyCalculator.usd_to_pln(250.50)} PLN")

print("\nConverting PLN to USD:")
print(f"400 PLN = {CurrencyCalculator.pln_to_usd(400)} USD")
print(f"1000 PLN = {CurrencyCalculator.pln_to_usd(1000)} USD")
