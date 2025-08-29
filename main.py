import checkout
import numpy as np
print("\nWelcome to the hotel")
while True:
    print("1. Check-in")
    print("2. Check-out")
    print("3. About Hotel")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("1.Double AC Room")
        print("2.Double Non AC Room")
        print("3.Single AC Room")
        print("4.Single Non AC Room")
        room_choice = int(input("Enter your room choice: "))
        if room_choice == 1:
            checkout.checkin(sql = "SELECT * FROM room WHERE room_type = 'double_ac' AND room_status = 'vacant'")
            room_no = int(input("Enter a room number: "))
            room_booking = checkout.checkin(sql = "SELECT room_no FROM room WHERE room_type = 'double_ac'AND room_status='vacant'")
            flag = False
            for i in room_booking:
                if i[0] == room_no:
                    flag = True
                    break
            if flag == True:
                id = np.random.randint(1,100)
                name = input("Enter your name: ")
                address = input("Enter your address: ")
                phone = input("Enter your phone number: ")
                checkout.checkin(sql = "UPDATE room SET room_status = 'booked' WHERE room_no = " + str(room_no))
                checkout.add(mysql = "INSERT INTO guests(id,customer_name,customer_address,customer_phonenumber,room_no) VALUES(%s,%s,%s,%s,%s)",data = (id,name,address,phone,room_no))
                print(f"Room {room_no} booked successfully")
                print(f'Your id is {id}.Please remember your id.')
            else:
                print(f"Room {room_no} is not available")
        elif room_choice == 2:
            checkout.checkin(sql = "SELECT * FROM room WHERE room_type = 'double_non_ac' AND room_status = 'vacant'")
            room_no = int(input("Enter a room number: "))
            room_booking = checkout.checkin(sql = "SELECT room_no FROM room WHERE room_type = 'double_ac'AND room_status='vacant'")
            flag = False
            for i in room_booking:
                if i[0] == room_no:
                    flag = True
                    break
            if flag == True:
                id = np.random.randint(100,200)
                name = input("Enter your name: ")
                address = input("Enter your address: ")
                phone = input("Enter your phone number: ")
                checkout.checkin(sql = "UPDATE room SET room_status = 'booked' WHERE room_no = " + str(room_no))
                checkout.add(mysql = "INSERT INTO guests(id,customer_name,customer_address,customer_phonenumber,room_no) VALUES(%s,%s,%s,%s,%s)",data = (id,name,address,phone,room_no))
                print(f"Room {room_no} booked successfully")
                print(f'Your id is {id}.Please remember your id.')
            else:
                print(f"Room {room_no} is not available")
        elif room_choice == 3:
            checkout.checkin(sql = "SELECT * FROM room WHERE room_type = 'single_ac' AND room_status = 'vacant'")
            room_no = int(input("Enter a room number: "))
            room_booking = checkout.checkin(sql = "SELECT room_no FROM room WHERE room_type = 'single_ac'AND room_status='vacant'")
            flag = False
            for i in room_booking:
                if i[0] == room_no:
                    flag = True
                    break
            if flag == True:
                id = np.random.randint(200,300)
                name = input("Enter your name: ")
                address = input("Enter your address: ")
                phone = input("Enter your phone number: ")
                checkout.checkin(sql = "UPDATE room SET room_status = 'booked' WHERE room_no = " + str(room_no))
                checkout.add(mysql = "INSERT INTO guests(id,customer_name,customer_address,customer_phonenumber,room_no) VALUES(%s,%s,%s,%s,%s)",data = (id,name,address,phone,room_no))
                print(f"Room {room_no} booked successfully")
                print(f'Your id is {id}.Please remember your id.')
            else:
                print(f"Room {room_no} is not available")
        elif room_choice == 4:
            checkout.checkin(sql = "SELECT * FROM room WHERE room_type = 'single_non_ac' AND room_status = 'vacant'")
            room_no = int(input("Enter a room number: "))
            room_booking = checkout.checkin(sql = "SELECT room_no FROM room WHERE room_type = 'single_non_ac'AND room_status='vacant'") 
            flag = False
            for i in room_booking:
                if i[0] == room_no:
                    flag = True
                    break
            if flag == True:
                id = np.random.randint(300,400)
                name = input("Enter your name: ")
                address = input("Enter your address: ")
                phone = input("Enter your phone number: ")
                checkout.checkin(sql = "UPDATE room SET room_status = 'booked' WHERE room_no = " + str(room_no))
                checkout.add(mysql = "INSERT INTO guests(id,customer_name,customer_address,customer_phonenumber,room_no) VALUES(%s,%s,%s,%s,%s)",data = (id,name,address,phone,room_no))
                print(f"Room {room_no} booked successfully")
                print(f'Your id is {id}.Please remember your id.')
        else:
            print("Invalid choice")
    elif choice == 2:
        room_no = int(input("Enter the room number for checkout: "))
        id = input("Enter your id: ")
        name = input("Enter your name: ")
        phone = input("Enter your phone number: ")
        auth1 = checkout.checkout(sql = "SELECT customer_name FROM guests WHERE id = \""+ id +"\" AND customer_name = \""+ name +"\"")
        auth2 = checkout.checkout(sql = "SELECT customer_phonenumber FROM guests WHERE id = \""+ id +"\" AND customer_phonenumber = \""+ str(phone) +"\"")
        if name in auth1[0] and phone in auth2[0]:
            print("Verification successful")
            rooms_booked = checkout.checkout(sql = "SELECT room_no FROM room WHERE room_status = 'booked'")
            room_already_booked=False
            for i in rooms_booked:
                if i[0] == room_no:
                    room_already_booked = True
                    break

            if room_already_booked: 
                checkout.checkout(sql = "UPDATE room SET room_status = 'vacant' WHERE room_no = " + str(room_no))
                checkout.checkout(sql = "DELETE FROM guests WHERE room_no = " + str(room_no))
                print(f"Room {room_no} checked out successfully")
            else:
                print(f"Room {room_no} is not booked")
        elif name in auth1[0] and phone not in auth2[0]:
            print("Verification failed.You have entered wrong phone number")
        elif name not in auth1[0] and phone in auth2[0]:
            print('Verification failed.You have entered wrong name')
        else:
            print("Please Enter correct details.")
    elif choice == 3:
        print("About Hotel")
        print("THANK YOU FOR VISITING OUR HOTEL!.\nOur Hotel is one of the best hotels in this city")
    elif choice == 4:
        break
    else :
        print("Invalid choice")