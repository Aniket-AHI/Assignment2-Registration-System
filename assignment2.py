# Name: Aniket Ahirwar
# Enrollment: 0103CS231054
# Batch: 6
# Batch Time : 12:10 pm to 1:50 pm

#  STUDENT REGISTREATION SYSTEM

students = {}  
logged_user = ''
logged = False


def register():
    global students

    print("\n Student Registration ")
    username = input("Enter username : ").strip()
    if username in students:
        print("Username already exists.")
        return

    password = input("Enter password: ").strip()
    name = input("Enter your full name: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone number: ").strip()
    age = input("Enter age: ").strip()
    gender = input("Enter gender: ").strip()
    course = input("Enter course name: ").strip()
    year = input("Enter year of study: ").strip()
    address = input("Enter address: ").strip()
    city = input("Enter city: ").strip()
    state = input("Enter state: ").strip()

    students[username] = {
        "password": password,
        "name": name,
        "email": email,
        "phone": phone,
        "age": age,
        "gender": gender,
        "course": course,
        "year": year,
        "address": address,
        "city": city,
        "state": state
    }
    print(f"\nRegistration successful for {name}!")


def login():
    global logged_user, logged

    if logged:
        print("\nYou are already logged in.")
        return

    print("\n Login ")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if username in students and students[username]["password"] == password:
        logged_user = username
        logged = True
        print(f"\nLogin successful! Welcome {students[username]['name']}.")
    else:
        print("\nInvalid username or password.")


def show_profile():
    global logged_user, logged, students

    if not logged:
        print("\nPlease login to view your profile.")
        return

    print("\n Student Profile ")
    profile = students[logged_user]
    for key, value in profile.items():
        if key != "password":
            print(f"{key.capitalize()}: {value}")


def update_profile():
    global logged_user, logged, students

    if not logged:
        print("\nPlease login to update your profile.")
        return

    print("\n Update Profile ")

    profile = students[logged_user]
    for key in profile.keys():
        if key == "password":
            continue
        new_value = input(f"Enter new {key} (current: {profile[key]}): ").strip()
        if new_value:
          profile[key] = new_value
    print("\nProfile updated successfully!")


def logout():
    global logged_user, logged
    if logged:
        print(f"\nUser {logged_user} logged out successfully.")
        logged_user = ''
        logged = False
    else:
        print("\nNo user is logged in currently.")


def terminate():
    print("\nYOU ARE OUT FROM THE SYSTEM.")
    exit()


def main():
    print("\n WELCOME TO LNCT GROUP OF COLLEGES BHOPAL")
    while True:
        response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

Select option (1/2/3/4/5/6/7): ''')

        if response == '1':
            register()
        elif response == '2':
            login()
        elif response == '3':
            show_profile()
        elif response == '4':
            update_profile()
        elif response == '5':
            logout()
        elif response == '6':
            continue
        elif response == '7':
            terminate()
        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()
