from queries import create_user, get_users, user_exists

if __name__ == "__main__":
    # create_user("Joe Rakesh", "rakeshjoe52@gmail.com")
    firstname = "Joe Test1"
    emailaddress = "test12@example.com"

    if not user_exists(firstname):
        print("New User Creation!")
        create_user(firstname, emailaddress)

    print(get_users())
    