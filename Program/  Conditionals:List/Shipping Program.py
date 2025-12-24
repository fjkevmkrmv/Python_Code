weight=float(input("What is your weight"))
print(weight)

#Ground Shippping
fc=20
ppp1=4.50
ppp2=9.00
ppp3=12.00
ppp4=14.25


if weight<=2:print(ppp1*fc)
elif 2<weight<=6:print(ppp2*fc)
elif 6<weight<=10:print(ppp3*fc)
elif weight>10: print(ppp4*fc)

