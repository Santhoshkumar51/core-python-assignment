class Movie_Ticket_Booking_System():
    def __init__(self,seats):
        self.tot_seats=seats
        self.booked_seats=[]
    def available_seats(self):
        l=[]
        for i in range(1,self.tot_seats+1):
            if(i not in self.booked_seats):
                l.append(i)
        print(f"Available Seats: {l}")
    def book_seat(self,seatno):
        if(seatno not in self.booked_seats):
            self.booked_seats.append(seatno)
            print(f"Booked Seats: {self.booked_seats}")
        else:
            print("Specified seat is already booked please select from the available seats")
            self.available_seats()
    def cancel_bookedseat(self,seatno):
        if(seatno in self.booked_seats):
            seat_pos=self.booked_seats.index(seatno)
            del self.booked_seats[seat_pos]
            print(f"Booked Seats: {self.booked_seats}")
        else:
            print(f" Seatno {seatno} is not booked yet")
            self.available_seats()
seats_capacity=(int)(input("enter no of seats in the hall"))
Hall1=Movie_Ticket_Booking_System(10)
Hall1.book_seat(3)
Hall1.book_seat(6)
Hall1.cancel_bookedseat(3)
Hall1.cancel_bookedseat(1)

