item=str(input("enter the name of the item:"))
quantity=int(input("quantity"))
price=float(input("price"))
discount=float(input("enter the discount"))
gst=float(input("enter the gst"))
bill=(quantity*price)
discount_amount=bill*(discount/100)
final_discount=bill-discount_amount
tax=final_discount+(gst/100)
total_bill_amount=tax
print("\n the total bill amount",total_bill_amount)

