# 1) Take the total withdrawal amount as input from the user and store it in `Amount`.
Amount=int(input("enter withdrawl amount:"))
note_100=Amount//100
note_50=(Amount%100)//50
note_10=((Amount%100)%50)//10
print("note_100",note_100)
print("note_50",note_50)
print("note_10",note_10)





