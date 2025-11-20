
NAME- APRATIM VIRULKAR 
ENROLLEMENT NO.- 0157AL231047
BATCH- CSE AIML (5TH SEM)
(TNP-(MTF)) - 10:30 A.M.


logged_user = ''
logged = False
users={}

def register():
    global users
    username=input("Enter your username: ")
    if username in users:
        print("This username already exists")
        return
    password= input("Enter a strong password: ")
    users[username] = password
    print(f"Your username is {username}")

def login():
    global logged, logged_user, users
    if logged:
        print("You are already logged in")
        return
    username=input("Enter your username: ")
    password=input("Enter your password: ")
    if users.get(username) == password:
        logged = True
        logged_user = username
        print("Successfully logged in")
    else:
        print("Invalid password")

def show_profile():
    global logged, logged_user
    if logged:
        print(f"Hi, welcome back {logged_user}")
    else:
        print("You are not logged in yet")
        login()

def update_profile():
    global users, logged, logged_user
    if logged:
        new_password = input("Enter the new password: ")
        users[logged_user] = new_password
        print("Password updated successfully.")
    else:
        print("You are not logged in yet")
        login()

def logout():
    global users, logged, logged_user
    if logged:
        logged = False
        logged_user = ''
        print("You are officially logged out")
    else:
        print("Already logged out")

def terminate():
    print("Exiting program. Goodbye!")
    exit()

def main():
    while True:
        print("\n Welcome to LNCT ")
        response = input('''\n
                Choose option:
                1. Registration
                2. Login
                3. Profile
                4. Update profile
                5. Logout
                6. Main Menu (Reload)
                7. Exit

                Select option (1/2/3/4/5/6/7):   ''')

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
            continue  # just reloads main menu
        elif response == '7':
            terminate()
        else:
            print("Invalid choice! Please try again.")

main()
