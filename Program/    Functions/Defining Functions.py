
 
# Step 5: call your function
def calculate_expenses(plane_ticket_price, car_rental_rate, hotel_rate, trip_time):
  car_rental_total=car_rental_rate*trip_time
  car_rental_totall=100*5
  print("Car Rental Total:", car_rental_totall, ":Car Rental Rate (100)* Trip Time (5)",)
  hotel_total=hotel_rate*trip_time-10
  hotel_totall=100*5-10
  print("Hotel Total:", hotel_totall, ":Hotel Rate (100)* Trip Time (5)",)
  trip_total=car_rental_total+hotel_total+plane_ticket_price
  print("Trip Total:", "Car Rental+Hotel Total+ Plane ticket (200)")
  return trip_total
  
print(calculate_expenses(200, 100, 100, 5))


