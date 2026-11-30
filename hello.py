def validate(score):
    if score>=70:
        print("Accepted!")
    else:
        print("Rejected!")

Data = []

print("==Welcome to AION Lead Validator==")

while True:
    name = input("Enter name > ") # Got name here

    while True:
        email = input("Enter email > ") # Got email here
        if "@" in email:
            break
        else:
            print("Invalid email. Enter again > ")

    phone = int(input("Enter phone number > "))
    score = int(input("Enter score > "))

    validate(score)

    Data.append([name, email, phone, score])
    print("Saved data: ", Data)

    user_reply = input("Do you want to add another lead or exit? (Type 'continue' to continue or 'exit' to exit) > ")
    if user_reply.lower() == "exit":
        break

print("\n===Session Finished===")
print("All data collected: ", Data)