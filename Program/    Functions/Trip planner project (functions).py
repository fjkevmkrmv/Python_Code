def trip_planner_welcome(name):
  print("Welocme to tripplanner v1.0", name)
trip_planner_welcome("your name")

def estimated_time_rounded(estimated_time):
  rounded_time=round(estimated_time)
  return rounded_time
estimate=estimated_time_rounded(4.53564356879809685)

def destination_setup(origin, destination, estimate, mode_of_transport="car"):
  print("Your trip starts off in", origin)
  print("And you are travelling to", destination)
  print("You will be travelling by", mode_of_transport)
  print("It will rake aproximateluy", str(estimate), "hours")
destination_setup("DY", "NYC", estimate,)





