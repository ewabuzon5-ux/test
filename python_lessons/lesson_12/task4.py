def safe_division(a: float, b: float):
    """
    Safely divides two numbers with error handling.
    
    Args:
        a: Dividend (number to be divided)
        b: Divisor (number to divide by)
        
    Returns:
        Result of division (a / b) or None if division by zero occurs
    """
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error: Division by zero!")
        return None


# Testowanie funkcji
print("Test 1 - Normal division:")
result1 = safe_division(10, 2)
print(f"10 / 2 = {result1}")

print("\nTest 2 - Division by zero:")
result2 = safe_division(10, 0)
print(f"Result: {result2}")

print("\nTest 3 - Negative numbers:")
result3 = safe_division(-15, 3)
print(f"-15 / 3 = {result3}")

print("\nTest 4 - Float division:")
result4 = safe_division(7, 3)
print(f"7 / 3 = {result4}")

print("\nTest 5 - Another division by zero:")
result5 = safe_division(100, 0)
print(f"Result: {result5}")

# Przykład użycia w warunku
print("\n--- Using in conditional ---")
result = safe_division(20, 4)
if result is not None:
    print(f"Division successful: {result}")
else:
    print("Division failed")

result = safe_division(20, 0)
if result is not None:
    print(f"Division successful: {result}")
else:
    print("Division failed")