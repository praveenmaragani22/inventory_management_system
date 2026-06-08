#inventory management system project:
shop=['oil','rice','dal','sugar']
qnt=[20,50,30,20]
price=[140,80,120,40]
income=[0,0,0,0]
total_amount=[]
users=[]
while True:
    print("---Inventory Management System---- Welcome to our shop---")
    print("1.Owner")
    print("2.user")
    print("3.exit")
    n = input("Enter choice of yours")
    owner_password = "admin@123"
    if n == '1':#owner section starts
        pwd=input("Enter password:")
        if pwd!=owner_password:
            print("worng pssword")
            continue
        while True:
            
            print("----Welcome to owner section-----")
            print("1.Add items")
            print("2.remove items")
            print("3.update Items")
            print("4.view inventory")
            print("5.view user details")
            print("6.report")
            print("7.itemzised profit")
            print("8.exit")
            choice=input("Enter choice")
            if choice == '1':
                z = input("Add any items")
                shop.append(z)
                x=int(input("enter qnt "))
                qnt.append(x)
                y = int(input("enter price "))
                price.append(y)
                income.append(0)
                print("Item added successfully")
                
            elif choice == '2':
                item = input("Enter Item name you want to be removed:")
                if item in shop:
                    index=shop.index(item)
                    del shop[index]
                    del qnt[index]
                    del price[index]
                    del income[index]
                    print("Item removed")
                else:
                    print("Item not found")

            elif choice == '3':
                item = input("Enter item name:")
                if item in shop:
                    index = shop.index(item)
                    qnt[index] = float(input("Enter new qnt of the item"))
                    price[index]=int(input("Enter new price of the item"))
                    print("Item updated")
                else:
                    print("Item not found")

            elif choice == '4':
                print("-"*50)
                print("Item\t\tQuantity\tPrice")
                print("-"*50)

                for i in range(len(shop)):
                    print(shop[i], "\t\t", qnt[i], "\t\t", price[i])

                print("-"*50)
                

            elif choice == '5':
                if len(users)==0:
                    print("No customer records found")

                else:

                    print("-"*70)
                    print("Name\t\tMobile\t\tBill Amount")
                    print("-"*70)

                    for c in users:
                        print(c[0],"\t\t",c[1],"\t",c[2])

                    print("-"*70)
                

            elif choice == '6':
                print("\n----- REPORT -----")

                for t in shop:
                    spent = float(input("How much you spent on " + t + " : "))
                    total_amount.append(spent)

                total_spent = sum(total_amount)
                total_income = sum(income)

                print("-"*50)
                print("Total amount spent today :", total_spent)
                print("Total amount earned today :", total_income)

                if total_income > total_spent:
                    print("Total Profit :", total_income - total_spent)

                elif total_spent > total_income:
                    print("Total Loss :", total_spent - total_income)

                else:
                    print("No Profit No Loss")

                print("-"*50)
                

            elif choice == '7':
                if len(total_amount) == 0:
                    print("Please generate Report first (Option 6)")

                else:
                    print("-"*60)#lines
                    print("Item\tSpent\tIncome\tProfit/Loss")#creates heading for tables
                    print("-"*60)#lines

                    for x in zip(shop, total_amount, income):
                        item_profit = x[2] - x[1]

                        if item_profit > 0:
                            result = "Profit " + str(item_profit)

                        elif item_profit < 0:
                            result = "Loss " + str(abs(item_profit))

                        else:
                            result = "No Profit No Loss"

                        print(x[0], "\t", x[1], "\t", x[2], "\t", result)

                    print("-"*60)

            elif choice == '8':
                break

            else:
                print("invalid choice")


    elif n == '2':#user section
        cart_items=[]
        cart_qnt=[]
        amt_cart=[]
        while True:
            print("-----user section-----")
            print('1.add cart')
            print("2.remove cart")
            print("3.modify cart")
            print("4.view cart")
            print("5.billing")
            print("6.exit")
            buy = input("Enter your choice")
            if buy == '1':
                while True:
                    item = input("Enter what item you want : ")
                    if item == 'done' or item == '  ':
                        print("items added successfully")
                        break
                            
                    if item in shop:
                        q = float(input("how much you want"))
                        idx = shop.index(item)
                        if q <= qnt[idx]:
                            amt = q*price[idx]
                                
                                
                            qnt[idx] = qnt[idx]-q
                            cart_items.append(item)
                            cart_qnt.append(q)
                            amt_cart.append(amt)
                            income[idx]=income[idx]+amt
                           
                               
                             
                        else:
                            print("out of stock")
                    else:
                        print(item,"is not there")

                     

                                
                                
                                
            elif buy == '2':
                item = input("Enter Item name you want to be removed:")
                if item in cart_items:
                    index=cart_items.index(item)
                    del cart_qnt[index]
                    del amt_cart[index]
                    
                    print("Item removed")
                else:
                    print("Item not found")
                

            elif buy == '3':
                item = input("Enter item name:")
                if item in cart_items:
                    index = cart_items.index(item)
                    cart_qnt[index] = float(input("Enter new qnt of the item"))
                    
                    print("Item updated")
                else:
                    print("Item not found")
                


            elif buy == '4':
                if len(cart_items)==0:
                    print("cart is empty")

                else:

                    print("-"*60)
                    print("Item\tQty\tAmount")
                    print("-"*60)

                    for i in range(len(cart_items)):
                        print(cart_items[i],"\t",cart_qnt[i],"\t",amt_cart[i])

                    print("-"*60)

            elif buy == '5':
                name = input("Enter you name for bill: ")
                number = int(input("Enter mobile Number:"))
                users.append([name,number,sum(amt_cart)])

                print("\nCustomer Name :",name)
                print("Mobile Number :",number)
                            
            
                print("*"*10,"SHOP BILL","*"*10)

                print("-"*60)
                print("Item\tQty\tPrice\tAmount")
                print("-"*40)

                for i in range(len(cart_items)):

                    idx = shop.index(cart_items[i])

                    print(cart_items[i],"\t",
                          cart_qnt[i],"\t",
                          price[idx],"\t",
                          amt_cart[i])

                print("-"*60)
                print("Total Bill :",sum(amt_cart))
                        
               

            elif buy == '6':
                print("thank you visit again")
                break
            else:
                print("invalid choice")

                
        


    elif n == '3':
        print("Thank you")
        break


    else:
        print("Invalid chice")
            
              
        
