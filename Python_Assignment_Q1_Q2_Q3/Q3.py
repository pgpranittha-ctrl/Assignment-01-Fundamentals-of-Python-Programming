# Q3.py
# Online Shopping Discount Eligibility

order_amount = float(input("Enter order amount: ₹"))
membership_status = input("Are you a member? (yes/no): ").strip().lower()

# Reject amounts outside the allowed range.
if order_amount < 0 or order_amount > 100000:
    print("Eligibility Status: Invalid Order")
    print("Please enter an amount between ₹0 and ₹1,00,000.")
else:
    # Apply the discount rules.
    if order_amount >= 5000:
        discount_percent = 15
    elif order_amount >= 2000 and membership_status == "yes":
        discount_percent = 10
    else:
        discount_percent = 0

    discount_amount = order_amount * discount_percent / 100
    final_amount = order_amount - discount_amount

    print(f"Original Amount: ₹{order_amount:.2f}")
    print(f"Discount Percentage: {discount_percent}%")
    print(f"Discount Amount: ₹{discount_amount:.2f}")
    print(f"Final Payable Amount: ₹{final_amount:.2f}")

    if discount_percent > 0:
        print("Eligibility Status: Eligible for discount")
    else:
        print("Eligibility Status: No discount")

# Test cases:
# 6000, no     -> 15% discount; final amount ₹5100.00
# 3000, yes    -> 10% discount; final amount ₹2700.00
# 1500, no     -> 0% discount; final amount ₹1500.00
# 100001, yes  -> Invalid Order
