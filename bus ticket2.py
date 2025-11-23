import random

# Reserved seats
ladies_seats = [1, 2, 3, 4, 5]
senior_seats = [6, 7, 8, 9, 10]
general_seats = list(range(11, 31))

booked_seats = {}    # Seat number: passenger details
waiting_list = []    # Waiting passengers list

print("Welcome to Bus Ticket Booking System")

n = int(input("for how many passengers u wanna book? "))

for i in range(n):
    print(f"\nPassenger {i+1} details:")
    name = input("Name: ")
    gender = input("Gender (male/female): ").strip().lower()
    age = int(input("Age: "))
    
    pref_input = input("Seat preference (seat number or none): ").strip().lower()
    if pref_input.isdigit():
        seat_pref = int(pref_input)
    else:
        seat_pref = None

    seat = None

    # if the user has given prefrence check  availability

    if seat_pref is not None and seat_pref not in booked_seats:
        seat = seat_pref
    else:
        # Ladies seats available check 
        if gender == 'female':
            available = []
            for s in ladies_seats:
                if s not in booked_seats:
                    available.append(s)
            if len(available) > 0:
                seat = random.choice(available)
        
        # Senior seats available check 
        if seat is None and age >= 60:
            available = []
            for s in senior_seats:
                if s not in booked_seats:
                    available.append(s)
            if len(available) > 0:
                seat = random.choice(available)
        
        # General seats available check 
        if seat is None:
            available = []
            for s in general_seats:
                if s not in booked_seats:
                    available.append(s)
            if len(available) > 0:
                seat = random.choice(available)
        
        # if general  seat is full check senior or ladies seats is available
        if seat is None:
            combined = ladies_seats + senior_seats
            available = []
            for s in combined:
                if s not in booked_seats:
                    available.append(s)
            if len(available) > 0:
                seat = random.choice(available)

    # Seat assign  or in waiting list 
    if seat is not None:
        booked_seats[seat] = {'name': name, 'gender': gender, 'age': age}
        print(f"{name} got the seat {seat} .")
    else:
        waiting_list.append({'name': name, 'gender': gender, 'age': age})
        print(f"Sorry {name}, currently you are in the waiting list.")

# Booking summary print 
print("\nBooking Complete!")
print("Confirmed Bookings:")


for seat in sorted(booked_seats):
    p = booked_seats[seat]
    print("Seat", seat, ":", p['name'], f"({p['gender']}, {p['age']})")


if len(waiting_list) > 0:
    print("\nWaiting List:")
    i = 1
    for p in waiting_list:
        print(i, p['name'], f"({p['gender']}, {p['age']})")
        i += 1

