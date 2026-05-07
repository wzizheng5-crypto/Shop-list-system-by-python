#define list
product_name=[]
quantity=[]
price=[]
sold_item=[]
updated_quantity=[]
revenue=[]
for i in range(0,3):
    #Input section
    name=input("Enter the name of product")
    q=int(input("Enter the quantity of the product"))
    p=float(input("Enter the price of the product"))
    sold=int(input("Enter how many items are sold"))
    
    #Sales Tracking
    r=sold*p
    new_quantity=q-sold
    product_name.append(name)
    quantity.append(q)
    price.append(p)
    sold_item.append(sold)
    updated_quantity.append(new_quantity)
    revenue.append(r)
    
total_revenue=sum(revenue)

#Output section
for j in range(0,3):
    print("The updated quantity of",product_name[j],"is",updated_quantity[j])

print("The final revenue is",total_revenue)
    