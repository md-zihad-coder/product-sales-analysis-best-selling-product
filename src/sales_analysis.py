import numpy as np
sales_amount=np.genfromtxt('sales_data.csv',delimiter=',',skip_header=1,usecols=4)
quintity_sold=np.genfromtxt('sales_data.csv',delimiter=',',skip_header=1,usecols=5)
product_id=np.genfromtxt('sales_data.csv',delimiter=',',skip_header=1,usecols=0)

#print("total sales amount : ",sum(sales_amount)) #total revenue
s=np.isnan(sales_amount)
#print(sum(s))   
uniqe_pro=np.unique(product_id) #unique producat id 
#print(uniqe_pro)
t_qty=[]
for pad in uniqe_pro:
    qty=np.nansum(quintity_sold[product_id==pad])
    t_qty.append(qty)
index_pr=np.argmax(t_qty)
print(index_pr) #best selling procduct index
print("Best selling product id : ", int(uniqe_pro[index_pr]))

    
