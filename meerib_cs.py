# Meerib Naeem 11B
# Project: Onlime grocery shopping cart
# This project stimulates an online shopping cart. It has features such as add, removing, updating items. It also gives us a recipt with tax payment and delivery fees

print("--------- WELCOME TO MY GROCERY STORE -----------")
print()

#prices
price = {
    "apple": 2,
    "banana": 1,
    "orange": 2,
    "tomato": 2,
    "potato": 2,
    "onion": 2,
    "milk": 3,
    "eggs":4,
    "butter": 5,
    "cheese": 6,
    "bread": 3,
    "rice": 5,
    "pasta": 2,
    "chicken": 8,
    "beef": 10,
    "fish": 9,
    "sugar": 3,
    "salt": 1,
    "oil": 5,
    "water": 1,
    "juice": 4,
    "coffee": 7,
    "tea": 4,
    "chips": 3,
    "chocolate": 3
}
print()

#promocode/cupons
cupon={"RED67":10,"MYSTORE":15,"GROCERY":7}

print("All the avaliable items are as follows")
for item,pr in price.items():
    print(f"{item} - AED {pr}")

print()

print("""This is what you can do with your cart
    1.Add a new item to your cart
    2.Display all items in your cart
    3.Search for an item in your cart
    4.Update information 
    5.Delete an item from your cart
    6.Generate a summary
    7.Order""")

print()

cart={}
while True:
    
    # choice
    while True:
        ch=int(input("Enter your choice "))
        if ch not in [1,2,3,4,5,6,7]:
            print("choice has to be between 1 and 7")
        else:
            break
    
    print()
    
    #option 7
    if ch==7:
        code=input("Enter promocode if any, else NIL. ")
        
        print("Your reciept is as follows")
        print()
        
        #the following is the code for the recipt
        print("--------------------------")
        print("----MY GROCERY STORE----")
        print("           Recipt")
        i=1
        subtotal=0
        for key, value in cart.items():
            print(f"{i}.  {key} × {value[0]} -- AED {value[0]*value[1]}")
            i+=1
            subtotal+=value[0]*value[1]
        tax=subtotal*0.25
        dis=cupon.get(code,0)
        print(f"PROMOCODE Discount -- AED {dis}")
        print(f"Subtotal -- AED {subtotal}")
        print(f"Delivery Charge -- AED 2")
        print(f"Tax -- AED {tax}")
        if dis<subtotal:
            print(f"  Total -- AED {subtotal-dis+2+tax}")
        else:
            print(f"  Total -- AED {2+tax}")
        print()
        print("----------------------------")
        
        print("Thank you for shopping!")
        break
    
    # option 1
    elif ch==1:
        n=int(input("how many items do u want to add? "))
        i=0
        print("Please enter 'STOP' if you want to stop adding items")
        print()
        
        #the following is to adf items to the cart
        while i<n:
            item=input("What item do you want to add? ").lower()
            #this if stratment is to stop if tge user enters "stop"
            if item=="stop":
                break
            if item in price:
                if item in cart:
                    print(f"{item} already exists in your cart")
                else:
                    amt=int(input(f"How many of {item} do you want to add? "))
                    cart.update({item:[amt,price[item]*amt]})
                    i+=1
            else:
                print("Sorry, we do not sell this item")
    
    # option 2
    elif ch==2:
        if cart:
            for item,amt in cart.items():
                print(f"{amt[0]} {item} -- AED {amt[1]}")
        else:
            print("cart is empty")
    
    # option 3
    elif ch==3:
        item=input("What item are u looking for? ").lower()
        if item in cart:
           print(f"amount: {cart[item][0]}, price: {cart[item][1]}")
        else:
           print("This item not in cart")

    
    # option 4
    elif ch==4:
        item=input("What item do you want to update? ").lower()
        if item not in cart:
            print("Item does not exist in cart")
        else:
            amt=int(input("what is the new amount "))
            cart[item]=[amt,price[item]*amt]
            
    # option 5 
    elif ch==5:
        item=input("What item do you want to delete? ").lower()
        if item not in cart:
            print("Item does not exist")
        else:
            del cart[item]
            
    # option 6
    elif ch==6:
        if cart:
            ma = ""
            mi = ""
            max_price = None
            min_price = None
            tot_itm = 0
            total = 0

            for item, details in cart.items():
                amt = details[0]
                price = details[1]

                if max_price is None or price > max_price:
                    max_price = price
                    ma = item
 
                if min_price is None or price < min_price:
                    min_price = price
                    mi = item

                tot_itm += amt
                total += price*amt
        
            print(f"""The item with the most price is {ma} 
            The item with the least price is {mi} 
            The total number of items is {tot_itm} 
            The total bill is AED {total} without dicount considered""")
        else: 
            print("Cart is empty")      
            
    print()
                