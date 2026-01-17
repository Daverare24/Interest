# Simple Interest Calculator

# Input values
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest (%): "))
time = float(input("Enter the time (in years): "))

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Total Amount
total_amount = principal + simple_interest

# Output
print("\n--- Simple Interest Calculation ---")
print("Principal Amount:", principal)
print("Rate of Interest:", rate, "%")
print("Time Period:", time, "years")
print("Simple Interest:", simple_interest)
print("Total Amount:", total_amount)
