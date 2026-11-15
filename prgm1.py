now= int(input("Enter the current year:"))
year = int(input("Enter the future year:"))
print("Leap Years:")
for yr in range(now,year+1):
    if((yr%4==0) and yr%100!=0 or yr%400==0):
        print(yr) 
