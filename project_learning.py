credentials = {"isaac": "1234" }



#---------------sign in function-----------------
def sign_in():
    request = input("are you new ? [yes/no]:    ").strip().lower()
   
    if request == "yes":
        username = input("enter a new username:   ").strip()
        password = input("enter a new password:   ").strip()
        
        if username in credentials:
            print("username already exists")
            print("sending you to log in")
            login_in()
        else:
            credentials[username] = password
            print("account created successfully")
            print("redirecting to login")
            login_in()
   
    elif request == "no":
        login_in()

    else:
        print("error, please enter [yes/no]")
        sign_in()

#---------------log in function-----------------
def login_in():
    trial = 3
    while trial > 0:
        username = input("what's your username?   ").strip()
        password = input("what's your password?   ").strip()

        if username in credentials and password == credentials[username]:
            home(username)
            return 
        
        elif username not in credentials:
            trial -= 1
            print(f" Username not found. you have {trial} trials left")

        elif password != credentials[username]:
            trial -= 1
            print(f" Wrong password. you have {trial} trials left")
        else:
            trial -= 1
            print(f" Invalid credentials. you have {trial} trials left")    
        
    print("you have exhausted all trials")

    retry = input("do you want to sign in again? [yes/no]:   ").strip().lower()
    if retry == "yes":
        login_in()
    else:
        print("goodbye!")
    
    
#---------------home function-----------------
def home(username):
    while True:
        print(f"hello, {username} which service do you want ")
        service = input("1. deposit \n2. withdraw \n3. transfer \n4. logout \nchoose a number between 1-4:   ").strip()
        try:
            if int(service) == 1:
                print("initiating.... deposit")
                print("enter account number")
            elif int(service) == 2:
                print("initiating.... withdraw")
                print("enter account amount")
            elif int(service) == 3:
                print("initiating.... transfer")
                print("enter account number")
            elif int(service) == 4:
                print("logging out...")
                sign_in()
                break
            else:
                print("enter a number between 1-4")
        except:
            print("enter a valid number")

sign_in()