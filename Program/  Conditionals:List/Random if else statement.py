import random

name=input("what is your name")
question=("Lottery winning chances")
answer=""
random_number=input(float())
random_number=random.randint(1,8)

if random_number==1:answer="Yes definitely"
elif random_number==2:answer="No"
elif random_number==3:answer="Maybe"
elif random_number==4:answer="May the force be with you"
elif random_number==5:answer="Gracias"
elif random_number==6:answer="hola"
elif random_number==7:answer="hold up"
elif random_number==8:answer="yada"
else:answer="nada"

print(name,"asks", question)
print("Magic witch says:", answer)


