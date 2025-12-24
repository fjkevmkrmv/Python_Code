#Creating a program to calculate haircut effeciency

#Carly's Clippers

#You are the Data Analyst at Carly’s Clippers, the newest hair salon on the block. Your job is to go through the lists of data that have been collected in the past couple of weeks. You will be calculating some important metrics that Carly can use to plan out the operation of the business for the rest of the month.

#You have been provided with three lists:

#hairstyles: the names of the cuts offered at Carly’s Clippers.
#prices: the price of each hairstyle in the hairstyles list.
#last_week: the number of purchases for each hairstyle type in the last week.
#Each index in hairstyles corresponds to an associated index in prices and last_week.

#Tasks

#Carly wants to be able to market her low prices. We want to find out what the average price of a cut is.

#First, let’s sum up all the prices of haircuts. Create a variable total_price, and set it to 0.

hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]


#Loop through the prices list and add each price to the variable total_price.


#After your loop, create a variable called average_price that is the total_price divided by the number of prices.

#You can get the number of prices by using the len() function.

#Average

#Print the value of average_price so the output looks like:

#Average Haircut Price: <average_price>

#Copy to Clipboard


#That average price is more expensive than Carly thought it would be! She wants to cut all prices by 5 dollars.

#Use a list comprehension to make a list called new_prices, which has each element in prices minus 5.


#Print new_prices.

#Revenue:

#Carly really wants to make sure that Carly’s Clippers is a profitable endeavor. She first wants to know how much revenue was brought in last week.

#Create a variable called total_revenue and set it to 0.


#Use a for loop to create a variable i that goes from 0 to len(hairstyles)

#Hint: You can use range() to do this!


#Add the product of prices[i] (the price of the haircut at position i) and last_week[i] (the number of people who got the haircut at position i) to total_revenue at each step.


#After your loop, print the value of total_revenue, so the output looks like:

#Total Revenue: <total_revenue>

#Copy to Clipboard


#Find the average daily revenue by dividing total_revenue by 7. Call this number average_daily_revenue and print it out.


#Carly thinks she can bring in more customers by advertising all of the haircuts she has that are under 30 dollars.

#Use a list comprehension to create a list called cuts_under_30 that has the entry hairstyles[i] for each i for which new_prices[i] is less than 30.

#You can use range(len(new_prices)) in your list comprehension to make i go from 0 to the last index of new_prices.


#Print cuts_under_30.



total_price=0
for price in prices:
  total_price+=price
print("Total Price:", total_price)

average_price= total_price/len(prices)
print("Average HC price:", average_price)

new_prices=[i-5 for i in prices]
print ("New Prices:", new_prices)

total_revenue=(0)


total_revenue = [price*num for price, num in zip(prices, last_week)]
print("Total Revenue:", sum(total_revenue))

#second method 4 total revenue
#for i in range(len(hairstyles)):
  #total_revenue+= prices[i] * last_week[i]
#print ("Total Revenue:", total_revenue)

#add or delete su, when error
Daily_Revenue= sum(total_revenue)/7

print("Daily Revenue:", Daily_Revenue)

list_cuts_under_30=[hairstyles[i] for i in range(len(hairstyles)) if new_prices[i]<30]

print("HC under 30:", list_cuts_under_30)


