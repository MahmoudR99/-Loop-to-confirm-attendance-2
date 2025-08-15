                                           #Loop to confirm attendance 2
invited_persons = input("Enter the invited persons names separated by comma: \n")
splited_invited_persons = invited_persons.split(',')
for person in splited_invited_persons:
    print("\n")
    print(person)
    print("\n")
    attending = input("Is this person attending? (Yes or No) ")
    if attending.lower() != 'yes' and attending.lower() != 'no':
        print("Please type only (Yes , No) ")
        exit()
    elif attending.lower() == 'yes':
        print("Attendance confirmed") 
    else:
        print("Attendance not confirmed")
    print("-------------------------------------------------")