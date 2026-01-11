## LISTS
dietary_restrictions = ["halal", "kosher", "vegetarian", "vegan", "pescatarian", "gluten free", "lactose intolerant"]

##FUNCTIONS
def sign_up():
    import bcrypt
    symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "[", "]"] #list of eligible symbols
    username = str(input("Enter your desired username: "))
    password = "      "
    #Following variables are to determine whether they meet the password requirements. True if they do, False if they don't.
    upper = False
    lower = False
    symbol = False
    number = False
    while (upper == False or lower == False or symbol == False or number == False):#While loop to continuously ask the user to create a password that meets ALL requirements
        upper = False
        lower = False
        symbol = False
        number = False
        while len(password) < 6: #Makes sure the password is at least 6 characters long
            print("Please make a password with at least 6 characters.")
            password = str(input("Enter your desired password: "))
        for i in range(len(password)): #Checks if the password has an uppercase letter
            if password[i].isalpha() == True:
                if password[i].isupper() == True:
                    upper = True
                    break
            else:
                upper = False
        if upper == False:
            print("Please include an uppercase letter for your password.")

        for i in range(len(password)):#Checks if the password has a lowercase letter
            if password[i].isalpha() == True:
                if password[i].islower() == True:
                    lower = True
                    break
            else:
                lower = False
        if lower == False:
            print("Please include a lowercase letter for your password.")

        for i in range(len(password)): #Checks if the password has one of the eligible symbols
            if password[i].isalpha() == False:
                for j in range(len(symbols)):
                    if password[i] == symbols[j]:
                        symbol = True
                        break
                    else:
                        symbol = False
            if symbol == True:
                break
        if symbol == False:
            print("Please include a symbol for your password.")

        for i in range(len(password)): #Checks if the password has a digit
            if password[i].isnumeric() == True:
                number = True
                break
            else:
                number = False
        if number == False:
            print("Please include a number for your password.")

        if upper == True and lower == True and number == True and symbol == True: #If all password requirements are meant, then it breaks out of the while loop
            break
        password = str(input("Enter your desired password: "))

    hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt() ).decode('utf-8') #Once all password requirements are met, it then gets turned into a hash for extra security.
    file = open("users.csv", "a")
    file.write(f"{username}, {hash} \n") #The following hash is stored in the users.csv file
    file.close()
def authenticate():
    import bcrypt
    account = str(input("Do you have an account? Please answer with yes or no: ")) #Asks user if they have an account
    while account != "yes" and account != "no":
        account = str(input("Do you have an account? Please answer with yes or no: "))
    while account == "no": #If user does not have an account, it calls the sign up function for the user to create an account
        sign_up()
        account = str(input("Do you have an account? Please answer with yes or no: "))
    userid = str(input("Log in with your username: ")) #Asks for the user's username and password
    password = str(input("Log in with your password: "))
    hash_check = False
    user_check = False
    while hash_check == False or user_check == False: #While loop to make sure their username and password exists within the users.csv file
        file = open("users.csv")
        for line in file: #Checking the users.csv file
            users = line.split(",")
            user_hash = users[1].strip()
            user = users[0].strip()
            hash = user_hash
            hash_check = bcrypt.checkpw( password.encode('utf-8'), hash.encode('utf-8'))
            if hash_check == True: #Checks every stored hash password in users.csv file to see if they match the user's inputted password
                if user == userid: #Checks if the user's inputted username matches the one in users.csv with the associated password
                    user_check = True
                    break
        file.close()
        if hash_check == False or user_check == False: #If inputted username and password does not match any usernames and passwords stored within users.csv, then it asks the user to try again.
            print("Username and password does not match existing userids. Try again.")
            userid = str(input("Log in with your username: "))
            password = str(input("Log in with your password: "))
        if hash_check == True and user_check == True:
            break
    print(f"Successfully logged in. Welcome {userid}.")
    return userid
def find_recipe(difficulty, diet):
    recipes = [['Smoothie', 'easy', ['lactose intolerant']], 
               ['Salad', 'easy', ['none']], 
               ['Baked Salmon', 'mild', ['vegan', 'vegetarian']], 
               ['Beef Wellington', 'challenging', ['pescatarian', 'vegan', 'vegetarian']], 
               ['buttered chicken', 'mild', ['pescatarian', 'vegetarian', 'vegan']], 
               ['lentil soup', 'mild', ['none']]]
    
    recipes_available = []
    
    for i in range(len(recipes)):
        # Check if difficulty matches
        if recipes[i][1] == difficulty:
            # If user has no dietary restrictions ("none"), include all matching difficulty recipes
            if diet[0] == "none":
                recipes_available.append(recipes[i][0])
            else:
                # Check if recipe has any dietary restrictions that conflict with user's diet
                has_conflict = False
                for recipe_diet in recipes[i][2]:
                    for user_diet in diet:
                        if recipe_diet == user_diet:
                            has_conflict = True
                            break
                    if has_conflict:
                        break
                
                # Only add the recipe if it has NO conflicting dietary restrictions
                if not has_conflict:
                    recipes_available.append(recipes[i][0])
    
    return recipes_available
def open_recipes():
    recipes = []
    file = open("filter_recipes.csv", "r")
    for line in file:
        row = line.split(", ")
        row[-1] = row[-1].strip()
        restriction = []
        x = len(row)-1
        for i in range(len(row)-2):
            restriction.append(row[x])
            row.remove(row[x])
            x -= 1
        row.append(restriction)
        recipes.append(row)
    file.close()
    return recipes
def add_recipe(name, difficulty, restrictions):
    file = open("filter_recipes.csv", "a")
    file.write(name+", "+difficulty+", ")
    for i in range(len(restrictions)-1):
        file.write(restrictions[i]+", ")
    file.write(restrictions[-1]+"\n")
    file.close()

## CLASSES
class FindRecipeFilter:
    def __init__(self, difficulty: str, ingredients: list, diet: list):
        self.difficulty = difficulty
        self.ingredients = ingredients
        self.diet = diet
    def change_difficulty(self):
        print(f"The current difficulty is {self.difficulty}.")
        self.difficulty = str(input("Choose a difficulty for cooking recipes; please enter 'easy', 'mild', or 'challenging': "))
    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)
    def remove_ingredient(self, ingredient):
        self.ingredients.remove(ingredient)
    def add_diet(self, restriction):
        self.diet.append(restriction)
        for i in range(len(self.diet)-1):
            if self.diet[i] == "none":
                self.diet.remove("none")
            else:
                break
    def remove_diet(self, restriction):
        self.diet.remove(restriction)
        if self.diet == []:
            self.diet.append("none")
    def print_filters(self):
        difficulty = f"Difficulty: {self.difficulty}"
        ingredients = "Current ingredients: "
        for i in range(len(self.ingredients)-1):
            ingredients += str(self.ingredients[i])+", "
        ingredients += str(self.ingredients[-1])
        diet = "Dietary restrictions: "
        if len(self.diet)> 1:
            for i in range(len(self.diet)-1):
                diet += str(self.diet[i])+", "
            diet += str(self.diet[-1])
        else:
            diet+= str(self.diet[0])
        final = difficulty+"\n"+ingredients+"\n"+diet
        print(final)
    def return_variables(self):

        return self.difficulty, self.diet  
    def __str__(self):
        difficulty = f"Difficulty: {self.difficulty}"
        ingredients = "Current ingredients: "
        for i in range(len(self.ingredients)-1):
            ingredients += str(self.ingredients[i])+", "
        ingredients += str(self.ingredients[-1])
        diet = "Dietary restrictions: "
        if len(self.diet)> 1:
            for i in range(len(self.diet)-1):
                diet += str(self.diet[i])+", "
            diet += str(self.diet[-1])
        else:
            diet+= str(self.diet[0])
        final = difficulty+"\n"+ingredients+"\n"+diet
        return final

## MAIN
print("Welcome to Campus Caterpllars! Your best friend and your favourite tool for cooking and meal plans!")
print("Options:\n 1) Search for Recipes\n 2) Post Recipe\n 3) Log In\n")
option = int(input("Please choose an option: "))
if option == 1:
    difficulty = str(input("Please choose a difficulty for the recipe\n 'easy', 'mild', 'challenging'\n: "))
    ingredients = str(input("Enter the ingredients you have/you want to use(please seperate your ingredients with commas): "))
    ingredients = ingredients.split(",")
    diet = str(input("Enter any of the following dietary restrictions and seperate them with commas\n'halal', 'kosher', 'vegetarian', 'vegan', 'pescatarian', 'gluten free', 'lactose intolerant', 'none'\n: "))
    diet = diet.split(",")
    filter = FindRecipeFilter(difficulty, ingredients, diet)
    print(filter)
    edit = str(input("Do you want to edit the filter(Answer with 'yes' or 'no')? "))
    while edit != 'no':
        action = int(input("What do you want to edit?\n1) Change difficulty\n2) Add ingredient\n3) Remove ingredient\n4) Add diet restriction\n5) Remove diet restriction\n: "))
        if action == 1:
            difficulty = filter.change_difficulty()
        elif action == 2:
            add_ingred = str(input("Enter one ingredient you want to add: "))
            filter.add_ingredient(add_ingred)
        elif action == 3:
            rem_ingred = str(input("Enter what ingredient you want to remove: "))
            filter.remove_ingredient(rem_ingred)
        elif action == 4:
            add_diets = str(input("Enter the diet restriction you want to add: "))
            filter.add_diet(add_diets)
        elif action == 5:
            rem_diets = str(input("Enter the diet restriction you want to remove: "))
            filter.remove_diet(rem_diets)
        filter.print_filters()
        edit = str(input("Do you want to edit the filter(Answer with 'yes' or 'no')? "))
    chosen_difficulty, chosen_diets = filter.return_variables()
    recipe = find_recipe(chosen_difficulty, chosen_diets)
    print(f"Recipes found: ", end="")
    for i in range(len(recipe)-1):
        print(recipe[i]+", ", end="")
    print(recipe[-1])   
elif option == 2:
    recipe_name = str(input("Enter the name of your recipe: "))
    recipe_difficulty = str(input("Enter the difficulty of your recipe: "))
    recipe_diets = str(input("Enter any dietary restrictions for this recipe(seperated by commas): "))
    recipe_diets = recipe_diets.split(",")
    add_recipe(recipe_name, recipe_difficulty, recipe_diets)
elif option == 3:
    userid = authenticate()

#file = open("filter_recipes.csv", "a")
#file.write("Smoothie, easy, lactose intolerant\nSalad, easy, none\nBaked Salmon, mild, vegetarian, vegan\nBeef Wellington, challenging, vegetarian, vegan, pescatarian\n")
#file.close()
#add_recipe("buttered chicken", "mild", ["vegan", "vegetarian", "pescatarian"])