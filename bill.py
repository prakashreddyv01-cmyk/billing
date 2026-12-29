    from datetime import datetime

    name= ("enter your name:")
    #List of items
    lists='''
    Rice  Rs 20/kg
    sugar RS40/kg
    salt  Rs 20/kg
    oil   RS100/lit
    Paneer Rs 110/kg
    maggi Rs 50/kg
    Boost Rs 90/each
    colgate Rs 85/each
    '''
    # declaration
    Price=0
    Pricelist=[]
    finalprice=0
    ilist=[]
    qlist=[]
    plist=[]
    totalprice=0
    #rate if items
    items={ 'rice':20,'sugar':30,'oil':100,'paneer':110,'maggi':50,'boost':90,'colgate':85 }
    option=int(input("for list of items prees 1:"))
    if option==1:
        print(lists)  
    for i in range (len(items)):
        inp1=int(input("if ypu want to buy press 1 or 2 for exit"))
        if inp1==2:
            break
        if inp1==1:
            item=input("enter your items:")
            quantity=int(input("Enter Quantity"))
            if item in items.keys():
                Price=quantity*(items[item])

                Pricelist.append((item,quantity,items,Price))
                totalprice+=Price
                itemlist = []
                list.append(item)
                Pricelist.append(Price)
                gst=(totalprice*5)/100
                finalamount =gst+totalprice
    else:
        print("sorry yoou enterd item is not available")
    inp=input("can i bill the items yes or no:")    
    if inp=='yes':
        pass
        if finalamount!=0:
            for i  in range(len(Pricelist)):
                print(i,list[i],plist[i])



                