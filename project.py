#  Alexanda Nakhle - 23036544 - Principles of Programming Assignment
import sys
class StockItem:

    StockCategory = "Car Accessories"
    user_choice = ""
    VAT = 1.175
    
    def __init__(self, stock_code, quantity, price):
#Try exception has been deployed here in order to make sure that valid variable assignments are used when a new object is instancised
        if not (isinstance(stock_code, str)and isinstance(quantity, int) and  isinstance(price, float)):
            raise ValueError("Invalid input, please enter valid values to Stock code, quantity and price.")
        self.__stock_code = stock_code
        self.__quantity = quantity
        self.__price = price
        self.__vat = 17.5
        self.__stock_diff = 0
              
    def set_stock_code(self, stock_code):
        self.__stock_code = stock_code
        
    def set_quantity(self, quantity):
        self.__quantity = quantity
        
    def set_price(self, price):
        self.__price = price
    
    def get_stock_name(self):
        return "Unknown Stock Name"
    
    def get_stock_desc(self):
        return "Unknown Stock Description"
    
    def get_stock_code(self):
        return self.__stock_code
    
    def get_quantity(self):
        return self.__quantity
    
    def get_price(self):
        return self.__price
    
    def get_vat(self):
        return self.__vat
    
    def get_stock_diff(self):
        return self.__stock_diff

    def price_before_vat(self):
        return self.__price
    
    def price_after_vat(self):
        return round(self.__price * StockItem.VAT, 2)
        
#Utilises the user_input_choice2 method, then uses the returned value to access the subsequent statements and increase stock levels by taking the str value of user_int_increase, converts it to an int, then increases the __Quantity variable and returns it.  
    def increase_stock(self):
        user_input = self.user_input_choice()
        if user_input.lower() == "y":
            try:
                user_int_increase = int(input("Please enter the amount of stock you would like to add to this item...\n"))
                if 0 < user_int_increase < 100:
                    self.__quantity += user_int_increase
                    self.__stock_diff = user_int_increase
                    print("\n--Stock is increased by " + str(self.get_stock_diff()) + " units--\n")
                else:
                    print("We cannot add that quantity to the system at this time...\n")  
            except (ValueError, TypeError) as e:
                print(f"ERROR - {e} - Please enter a valid integer to modify the stock level...\n")
        else:
            print("The stock amount has not been changed...\n")
                
#Utilises the user_input_choice2 method, Takes the str value of the UserIntSell variable, converts to an int variable and decreases the __Quantity variable and returns it.   
    def sell_stock(self):
        user_input = self.user_input_choice()
        if user_input.lower() == "y":
            try:
                user_int_sell = int(input("Please input the amount of stock sold...\n"))
                if 0 < user_int_sell <= self.__quantity:
                    self.__quantity -= user_int_sell
                    print("Stock Quantity has been sold!\n")
                    print("-- Stock amount has been decreased by " +str(user_int_sell) + " --\n")
                else:
                    print("Amount specified is not removed from the system...\n")
            except (TypeError, ValueError) as e:
                print(f"ERROR - {e} - Please enter a valid integer to modify the stock level...\n")
        else:
            print("Stock amount has not be changed...\n")
        
#Utilises the user_input_choice2 method, takes the str value of the new_price_str variable, converts it to a float variable and assigns it to __Price variable and returns it.     
    def adjust_price(self):
            user_input = self.user_input_choice()
            if user_input.lower() == "y":
                try:
                    new_price = float((input("Please enter the new price of this item...\n")))
                    self.__price = new_price
                    print(f"Price has been adjusted to £{self.__price:.2f}\n")
                except (TypeError,ValueError) :
                    print("ERROR - Invalid input, Price has not been modified") 
            else:
                print("Price has not been modified")
                
# The display_menu and user_input_choice methods are being classified as static methods because it doesn't depend on the instance state and is related to class-level operations.
    @staticmethod
    def display_menu():
        while True:
            try:
                print("-- Please select one of the following options to modify the generated stock item --\n")
                StockItem.user_choice = int(input("1. Increase Stock \n2. Decrease Stock \n3. Adjust Price\n4. Exit\n"))
                if StockItem.user_choice in (1, 2, 3, 4):
                    return StockItem.user_choice
                else:
                    raise ValueError
            except (ValueError):
                print("\nInvalid input, Please enter an integer\n")
                print(item2.__str__())
        
    @staticmethod        
    def user_input_menu(item2):    
            try:
                if StockItem.user_choice == 1:
                    item2.increase_stock()
                elif StockItem.user_choice == 2:
                    item2.sell_stock()
                elif StockItem.user_choice == 3:
                    item2.adjust_price()                   
                else:
                    raise ValueError
            except ValueError:
                print("ERROR - Invalid input, please enter an Integer")
                
#Instead of hard coding the statements needed to access the inner statements of the increase_stock, sell_stock and adjust_price functions, 
#I've created a method that prompts the user to answer a question, then return that value to the accessed method so that the subsequent statements can be executed.        
    def user_input_choice(self):
        try:                    
            user_input = input("\nDo you wish to modify this stock item?\n[Y] [N]\n")
            if user_input.lower() not in ('y', 'n'):
                raise ValueError                     
        except ValueError as e:
            print(f"\nERROR - {e} - Please enter an acceptable character to move foward with your query ('y' or 'n')\n") 
        return user_input #returns user input, makes code more robust and reuseable by all methods that will be accessed by the user.

    def __str__(self):
        return (
        "-- Item Information --\n" +
        "Stock Category - " + StockItem.StockCategory + "\n" +
        "Stock Code - " + self.get_stock_code() + "\n" + 
        "Stock Name - " + self.get_stock_name() + "\n" + 
        "Stock Description - " + self.get_stock_desc() +"\n" + 
        "Quantity - " + str(self.get_quantity()) + "\n" +
        f"Price before VAT - £{self.price_before_vat():.2f}\n" +
        f"Price after VAT (17.5%) - £{self.price_after_vat():.2f}" 
        )
## This class is in regards to Step 2, and utitlises the super() function to pull the variables from the stockItem Parent Class and utilise them in this class to generate a newe stock item that will take advantage of methods within the Parent class
class NavSys(StockItem):
    
    def __init__(self, stock_code, quantity, price, brand):
        try:
            super().__init__(stock_code, quantity, price)
            self.__brand = brand
        except ValueError:
            print("ERROR - Values used to create the stock item are not valid, item has not be created, please try again...\n")
        
    def get_stock_name(self):
        return "Navigation System"
    
    def get_stock_desc(self):
        return "GeoVision Sat Nav"
    
    def get_brand(self):
        return self.__brand
    
    def __str__(self):
        return super().__str__() + "\n" + "Brand Name - " + self.get_brand() + "\n"

        
## The commented out statements were used for testing in Step 1 of our Assignment.
    
##item1 = stockItem("W101", 99, 28.99 )
##print("\nCreating a stock with " + str(item1.get_quantity()) + " units, named " + item1.get_stock_name() + " with a price per unit of £" + str(item1.get_price()) + " and an assigned item code of " + item1.get_stock_code() + "\n")
##print(item1.__str__())


item2 = NavSys("W202",99, 29.99,"TomTom")
print("-- Welcome to the StockItem Database --\n")
print("Creating a stock with " + str(item2.get_quantity()) + " units, named " + item2.get_stock_name() + " with a price per unit of £" + str(item2.get_price()) + " and an assigned item code of " + item2.get_stock_code() + " and brand name " + item2.get_brand()+ "\n")

while True:
    print(item2.__str__())
    user_choice = StockItem.display_menu()
    
    if user_choice == 4:
        print("Goodbye.")
        break
    else:
        StockItem.user_input_menu(item2)