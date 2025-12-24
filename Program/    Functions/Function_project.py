# Uncomment this when you reach the "Use the Force" section
# train_mass = 22680
# train_acceleration = 10
# train_distance = 100
# bomb_mass = 1
#string addition with int couldalso be used in this
#Variable insertion expands the code irregularly, could have reduced it



# Write your code below: 

def f_to_c(f_tempf):
  c_temp = (f_tempf - 32) * 5/9
  print("100 F to C: ",c_temp)
f_to_c(100)

def c_to_f(c):
  f=(c*9/5) + 32
  print("1 C to F:", f)
c_to_f(0)

def get_force(m, a):
  force=m*a
  print("“The GE train supplies X Newtons of force.”, with X replaced by train_force by: ", force)
get_force(22680, 10)

def get_energy(m, c=3*10**8):
  e=m*(c**2)
  print("A 1kg bomb supplies X Joules:-", e)
get_energy(1)

def get_work(m, d, a):
  w= m*d*a
  print("The GE train does", int(w), "Joules of work over",  int(100),"meters" )
get_work( m=22680, d=100, a=10)

