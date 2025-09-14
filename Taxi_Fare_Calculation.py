def calc_farePrice(trips):
    if(len(trips)==0):
        print("There are no trips travelled yet")
    else:
        total_fare=0
        for i in range(len(trips)):
            fare=50+(trips[i]*10)
            print(f"Trip{i+1} fare: ${fare}")
            total_fare+=fare
        print(f"Total Fare: ${total_fare}")
number_of_trips = int(input("Enter the number of trips: "))
trips=[]
for i in range(number_of_trips):
    trip_distance=int(input(f"Enter distance of trip {i+1} : "))
    trips.append(trip_distance)
calc_farePrice(trips)