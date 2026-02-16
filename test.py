import pandas as pd
file=pd.read_excel("financial_loan.xlsx")

print(file)

#Total_load_application received
print("Total_load_application received")
d=file['id'].count()
print("Total fund amount: ",d)


# total_loan_application based on date
a=file[['id','issue_date']].groupby('issue_date').count()
print(a)
print("\n")
#Total_fund_amount based
print("Total_fund_amount based")
b=file['loan_amount'].sum()
print("Total fund amount: ",b)

print("\n")

#Total_amount_received
print("Total_amount_received")
c=file['total_payment'].sum()
print("Total amount receiver:",c)
print("\n")

#Average interest rate
print("Average interest rate")
e=file['int_rate'].mean()
print("Total amount receiver:",e)
print("\n")


#Average dti
print("Average dti")
f=file['dti'].mean()
print("Total amount receiver:",f)

