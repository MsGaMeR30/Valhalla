import math
import random
nam = input("Enter your name : ")
print("Welcome", nam, "to Valhalla")
while True:
    print(""""Where do you want to go ?
    1. Shop
    2. Restraunt
    3. Casino
    4. School
    5. Hall
    6. Type Exit to exit the city""")

    plc=input().title()
    if (plc=='Shop'):
        print('''Which Shop you want to visit :
        1. Cloth Shop
        2. Grocery Shop
        3. Stationary Shop''')

        shopchoice = input().title()
        if (shopchoice == 'Cloth Shop' or shopchoice == 'Cloth'):
            print("Welcome to Cloth Shop")
            print("What do you want to buy", nam, "?")

            clothes = {"Shirt": 800,"T-Shirt": 500,"Jeans": 1200,"Trouser": 900,"Jacket": 1800,"Kurta": 700,"Shorts": 400}
            cart = []

            while True:
                for cloth, price in clothes.items():
                    print(cloth, " - Rs.", price)
                print("")
                print("You use the following options to navigate:")
                print("--------------------------------------")
                print("1. Add cloth to cart")
                print("2. View cart")
                print("3. Generate final bill")
                print("--------------------------------------")

                choice = input("Enter your choice: ")

                if choice == "1":

                    item = input("Enter cloth name: ").title()

                    if item in clothes:
                        cart.append(item)
                        print(item, "added to your cart!")
                    else:
                        print("Sorry! This cloth is not available.")

                elif choice == "2":

                    print("---------- YOUR SHOPPING CART ----------")

                    if len(cart) == 0:
                        print("Cart is empty!")
                    else:
                        for item in cart:
                            print(item, "- Rs.", clothes[item])
                            print("")
                        print("---------------------------------------")

                elif choice == "3":

                    if len(cart) == 0:
                        print("Your cart is empty!")
                    else:

                        billno = random.randint(100000, 999999)
                        total = 0

                        print("Bill Number:", billno)

                        for item in cart:
                            price = clothes[item]
                            print(item, " - Rs.", price)
                            total = total + price

                        print("--------------------------------")
                        print("TOTAL BILL: Rs.", total)
                        print("================================")
                        print("Thank you for shopping!")
                        print("Visit Again!")

                        break

                else:
                    print("Invalid choice! Please try again.")


        elif(shopchoice == 'Grocery Shop' or shopchoice == 'Grocery'):
            print("Welcome to Grocery Shop")
            print("What do you want to buy", nam, "?")

            grocery = {"Rice": 50,"Wheat": 40,"Sugar": 60,"Salt": 20,"Oil": 120,"Milk": 30,"Eggs": 10}
            cart = []

            while True:
                for item, price in grocery.items():
                    print(item, " - Rs.", price)
                print("")
                print("You use the following options to navigate:")
                print("--------------------------------------")
                print("1. Add item to cart")
                print("2. View cart")
                print("3. Generate final bill")
                print("--------------------------------------")

                choice = input("Enter your choice: ")

                if choice == "1":

                    item = input("Enter item name: ").title()

                    if item in grocery:
                        cart.append(item)
                        print(item, "added to your cart!")
                    else:
                        print("Sorry! This item is not available.")

                elif choice == "2":

                    print("---------- YOUR SHOPPING CART ----------")

                    if len(cart) == 0:
                        print("Cart is empty!")
                    else:
                        for item in cart:
                            print(item, "- Rs.", grocery[item])
                            print("")
                        print("---------------------------------------")

                elif choice == "3":

                    if len(cart) == 0:
                        print("Your cart is empty!")
                    else:

                        billno = random.randint(100000, 999999)
                        total = 0

                        print("Bill Number:", billno)

                        for item in cart:
                            price = grocery[item]
                            print(item, " - Rs.", price)
                            total = total + price

                        print("--------------------------------")
                        print("TOTAL BILL: Rs.", total)
                        print("================================")
                        print("Thank you for shopping!")
                        print("Visit Again!")

                        break

                else:
                    print("Invalid choice! Please try again.")

        elif(shopchoice == 'Stationary Shop' or shopchoice == 'Stationary'):
            print("Welcome to Stationary Shop")
            print("What do you want to buy", nam, "?")

            stationary = {"Pen": 10,"Pencil": 5,"Eraser": 3,"Sharpener": 2,"Notebook": 20,"Marker": 15,"Highlighter": 12}
            cart = []

            while True:
                for item, price in stationary.items():
                    print(item, " - Rs.", price)
                print("")
                print("You use the following options to navigate:")
                print("--------------------------------------")
                print("1. Add item to cart")
                print("2. View cart")
                print("3. Generate final bill")
                print("--------------------------------------")

                choice = input("Enter your choice: ")

                if choice == "1":

                    item = input("Enter item name: ").title()

                    if item in stationary:
                        cart.append(item)
                        print(item, "added to your cart!")
                    else:
                        print("Sorry! This item is not available.")

                elif choice == "2":

                    print("---------- YOUR SHOPPING CART ----------")

                    if len(cart) == 0:
                        print("Cart is empty!")
                    else:
                        for item in cart:
                            print(item, "- Rs.", stationary[item])
                            print("")
                        print("---------------------------------------")

                elif choice == "3":

                    if len(cart) == 0:
                        print("Your cart is empty!")
                    else:

                        billno = random.randint(100000, 999999)
                        total = 0

                        print("Bill Number:", billno)

                        for item in cart:
                            price = stationary[item]
                            print(item, " - Rs.", price)
                            total = total + price

                        print("--------------------------------")
                        print("TOTAL BILL: Rs.", total)
                        print("================================")
                        print("Thank you for shopping!")
                        print("Visit Again!")

                        break

                else:
                    print("Invalid choice! Please try again.")
        else:
            print("No such Shop was found")

    elif (plc=='Restraunt'):
        print('''Which Restraunt you want to visit :
            1. Indian
            2. Multicusine''')
        rst=input().title()
        if (rst == 'Indian'):
            print("Welcome to Indian Restraunt")
            print("What do you want to eat", nam, "?")

            menu = {"Paneer Butter Masala": 250,"Dal Makhani": 200,"Butter Naan": 50,"Jeera Rice": 100,"Chicken Curry": 300,"Fish Fry": 350}
            order = []

            while True:
                for item, price in menu.items():
                    print(item, " - Rs.", price)
                print("")
                print("You use the following options to navigate:")
                print("--------------------------------------")
                print("1. Add item to order")
                print("2. View order")
                print("3. Generate final bill")
                print("--------------------------------------")

                choice = input("Enter your choice: ")

                if choice == "1":

                    item = input("Enter item name: ").title()

                    if item in menu:
                        order.append(item)
                        print(item, "added to your order!")
                    else:
                        print("Sorry! This item is not available.")

                elif choice == "2":

                    print("---------- YOUR ORDER ----------")

                    if len(order) == 0:
                        print("Order is empty!")
                    else:
                        for item in order:
                            print(item, "- Rs.", menu[item])
                            print("")
                        print("---------------------------------------")

                elif choice == "3":

                    if len(order) == 0:
                        print("Your order is empty!")
                    else:

                        billno = random.randint(100000, 999999)
                        total = 0

                        print("Bill Number:", billno)

                        for item in order:
                            price = menu[item]
                            print(item, " - Rs.", price)
                            total = total + price

                        print("--------------------------------")
                        print("TOTAL BILL: Rs.", total)
                        print("================================")
                        print("Thank you for dining with us!")
                        print("Visit Again!")

                        break

                else:
                    print("Invalid choice! Please try again.")
        elif(rst == 'Multicusine'):
            print("Welcome to Multicusine Restraunt")
            print("What do you want to eat", nam, "?")

            menu = {"Pizza": 400,"Burger": 150,"Pasta": 250,"Sushi": 300,"Tacos": 200,"Fried Rice": 180}
            order = []

            while True:
                for item, price in menu.items():
                    print(item, " - Rs.", price)
                print("")
                print("You use the following options to navigate:")
                print("--------------------------------------")
                print("1. Add item to order")
                print("2. View order")
                print("3. Generate final bill")
                print("--------------------------------------")

                choice = input("Enter your choice: ")

                if choice == "1":

                    item = input("Enter item name: ").title()

                    if item in menu:
                        order.append(item)
                        print(item, "added to your order!")
                    else:
                        print("Sorry! This item is not available.")

                elif choice == "2":

                    print("---------- YOUR ORDER ----------")

                    if len(order) == 0:
                        print("Order is empty!")
                    else:
                        for item in order:
                            print(item, "- Rs.", menu[item])
                            print("")
                        print("---------------------------------------")

                elif choice == "3":

                    if len(order) == 0:
                        print("Your order is empty!")
                    else:

                        billno = random.randint(100000, 999999)
                        total = 0

                        print("Bill Number:", billno)

                        for item in order:
                            price = menu[item]
                            print(item, " - Rs.", price)
                            total = total + price

                        print("--------------------------------")
                        print("TOTAL BILL: Rs.", total)
                        print("================================")
                        print("Thank you for dining with us!")
                        print("Visit Again!")

                        break

                else:
                    print("Invalid choice! Please try again.")
        else:
            print("No such Restraunt found")

    elif (plc=='casino' or plc =='Casino'):
        print('''What game you want to play :
        1. Dice Game
        2. Card Game''')
        game=input().title()
        if(game == 'Dice Game'):
            print("Welcome to Dice Game")
            print("You will be asked to guess the number on the dice")
            gsno=int(input("Guess the number on the dice (1-6): "))
            dice=random.randint(1,6)
            if(gsno==dice):
                print("Congratulations! You guessed the correct number", dice)
            else:
                print("Sorry! You guessed the wrong number. The correct number was", dice)
        elif(game == 'Card Game'):
            print("Welcome to Card Game")
            print("You will be asked to guess the card")
            gscd=input("Guess the card (Ace, 2, 3, 4, 5, 6, 7, 8, 9, 10, Jack, Queen, King): ").title()
            cards=["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
            card=random.choice(cards)
            if(gscd==card):
                print("Congratulations! You guessed the correct card", card)
            else:
                print("Sorry! You guessed the wrong card. The correct card was", card)
        else:
            print("No such game found")

    elif (plc == 'School'):
        print('Welcome to the School')
        print('''Which subject the test you want to give :
        1. Math
        2. Science
        3. History
        4. Geography''')
        subject = input("Enter your choice: ").title()
        print("You have selected", subject)
        if subject == "Math":
            print("Welcome to the Math Test")
            print("You will be asked 5 questions")
            score = 0
            for i in range(5):
                num1 = random.randint(1, 10)
                num2 = random.randint(1, 10)
                answer = num1 + num2
                user_answer = int(input("What is " + str(num1) + " + " + str(num2) + "? "))

                if user_answer == answer:
                    print("Correct!")
                    score += 1
                else:
                    print("Wrong! The correct answer is",answer)
            print(f"You scored {score} out of 5.")

        elif subject == "Science":
            print("Welcome to the Science Test")
            print("You will be asked 5 questions")
            score = 0
            questions = {
                "What planet is known as the Red Planet? ": "Mars",
                "What gas do plants absorb from the atmosphere? ": "Carbon Dioxide",
                "Which is the symbol for H2O? ": "Water",
                "What force keeps us on the ground? ": "Gravity",
                "What part of the cell contains genetic material? ": "Nucleus",}
            for question, correct_answer in questions.items():
                user_answer = input(question).title()
                if user_answer == correct_answer:
                    print("Correct!")
                    score += 1
                else:
                    print("Wrong! The correct answer is", correct_answer)

        elif subject == "History":
            print("Welcome to the History Test")
            print("You will be asked 5 questions")
            score = 0
            questions = {
                "Who was the first President of the United States? ": "George Washington",
                "In which year did World War II end? ": "1945",
                "Who was the first man to step on the moon? ": "Neil Armstrong",
                "Which ancient civilization built the pyramids? ": "Egyptians",
                "Who was the leader of the Soviet Union during World War II? ": "Joseph Stalin"}

            for question, correct_answer in questions.items():
                user_answer = input(question).title()
                if user_answer == correct_answer:
                    print("Correct!")
                    score += 1
                else:
                    print("Wrong! The correct answer is", correct_answer)

        elif subject == "Geography":
            print("Welcome to the Geography Test")
            print("You will be asked 5 questions")
            score = 0
            questions = {
                "What is the largest ocean on Earth? ": "Pacific Ocean",
                "Which country has the largest population? ": "India",
                "What is the capital of France? ": "Paris",
                "Which continent is known as the Dark Continent? ": "Africa",
                "What is the longest river in the world? ": "Nile River"}

            for question, correct_answer in questions.items():
                user_answer = input(question).title()
                if user_answer == correct_answer:
                    print("Correct!")
                    score += 1
                else:
                    print("Wrong! The correct answer is", correct_answer)

    elif (plc == 'Hall'):
        print("Welcome", nam, "to Valhalla Hall")
        print("I am the Hall Master, Odin.")
        print("would you like to hear about the history of Valhalla?")
        story = input("Enter Yes or No: ").title()
        if story == "Yes":
            print("Valhalla is a majestic hall located in Asgard, the realm of the gods in Norse mythology. It is ruled by Me, the Allfather and chief of the Aesir gods. Valhalla serves as a resting place for warriors who have died bravely in battle, known as the Einherjar. These chosen warriors are brought to Valhalla by the Valkyries, divine shieldmaidens who serve Odin. In Valhalla, the Einherjar spend their days training for the events of Ragnarok, the prophesied end of the world, and their nights feasting and celebrating in Odin's great hall. The hall is said to be filled with golden shields and spears, and its roof is made of shields that reflect the light of the sun. Valhalla represents honor, bravery, and eternal glory for those who have proven themselves worthy in battle.")
            print("My 2 sons, Thor and Loki, are also here in Valhalla. Thor is the god of thunder and wields the mighty hammer Mjolnir, while Loki is a trickster god known for his cunning and mischief. Together, we watch over the realms and ensure that the balance of power is maintained.")
            print("My dear friend, Heimdall, is the guardian of the Bifrost, the rainbow bridge that connects Asgard to Midgard (Earth). He possesses keen eyesight and hearing, allowing him to detect any threats approaching our realm. Heimdall's vigilance ensures that only those who are worthy may enter Valhalla.")
            print("Recently Some Victor Von Doom, Dr Doom erased whole multiverse and created his own universe. He is a powerful sorcerer and ruler of Latveria, known for his intellect and mastery of both science and magic. In this new universe, he has established himself as the supreme ruler, reshaping reality to his will. However, his actions have not gone unnoticed, and many heroes and villains from various dimensions are now seeking to challenge his authority and restore balance to the multiverse.")
            print("My son Thor was not able to defeat him and was killed by Dr Doom. I am now seeking a hero who can defeat Dr Doom and restore balance to the multiverse. Will you be that hero, ", nam, "?")
            print("I will be waiting for your answer in the Hall. Good luck, brave warrior!")
            hero = input("Enter Yes or No: ").title()
            if hero == "Yes":
                print("Thank you for accepting the challenge, ", nam, ". I have faith in your abilities. May the gods guide you on your quest to defeat Dr Doom and restore balance to the multiverse. Remember, courage and determination will be your greatest allies. Farewell, brave warrior!")
            else:
                print("I understand your decision, ", nam, ". It is not an easy task to face such a formidable foe. However, know that the fate of the multiverse rests in the hands of those willing to rise to the challenge. Should you change your mind, Valhalla will always welcome you back. Farewell, and may your path be filled with wisdom and strength.")
        else:
            print("I understand, ", nam, ". If you ever wish to learn about the history of Valhalla or seek guidance, you are always welcome here. May your journey be safe and filled with honor. Farewell, brave warrior!")


    elif (plc == 'Exit'):
        print("Thanks for visiting Valhalla")
        break

    else:
        print("No such place found")
    