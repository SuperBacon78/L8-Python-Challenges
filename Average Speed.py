A=int(input("Enter the first number: "))
B=int(input("Enter the second number: "))
C=int(input("Enter the third number: "))
average_speed=(A+B+C)/3
print("The average speed of the cyclist is:", average_speed, "mph")
if average_speed>A or average_speed>B or average_speed>C:
    print("The cyclist maintained a high average speed.")
elif average_speed<A or average_speed<B or average_speed<C:
    print("The cyclist's average speed was low.")
else:
    print("The cyclist's average speed was moderate.")
