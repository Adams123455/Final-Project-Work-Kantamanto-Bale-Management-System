"""_summary_
    """
from kanta_logic import Bale, Inventory
from kanta_utils import validate_price, change_currency



def display_menu():
   
    print("Welcome to to the Kantamanto Bale Managemnet System. Please enter a number to proceed:")
    print("1. Add new bale")
    print("2. Sell Bale")
    print("3. View all bales in stock")
    print("4. Search bale by ID")
    print("5. View bale stock report")
    print("6. Exit system")


def increase(inventory):
   
    print("Add new Bale")
    
    while True:  
      bale_id = input("Enter Bale ID:")
      bale_id = "B" + bale_id
      check = inventory.search_bale(bale_id)
      if check != 0:
            print("Bale exists.Please use a different ID")
      else:
            break
    category = input("Which category does this bale fall under e.g Shirts:")
    
    print("What is the grade of this bale?:")
    print("1. First Selection")
    print("2. Grade B")



    grade_choice = input("(Grade(1/2): ")

    if grade_choice == "1":
        grade = "First Selection"
    elif grade_choice == "2":
        grade = "Grade B"
    else:
        print("Invalid choice!. Process canceled. Please try again.")
        return
        
    price = input("Enter Purchase Price(GHS): ")
    purchase_price = validate_price(price) 
        
    if purchase_price == 0:
        print("invalid price!")
        return

    new_bale = Bale(bale_id, category, grade, purchase_price)
    inventory.addnew_bale(new_bale)
    print("New bale added successfully to stock.")
        
    
def decrease(inventory):
   
    print("Sell Bale")
    bale_id = input("Enter the bale you want to sell: ")
    result = inventory.sell_bale(bale_id)
    if result ==1:
        print("Bale sold successfully.")
    else:
        print("Bale not found in stock thus process failed.")
        
        
def view_all_(inventory):
   
    print("View Bale Inventory")
    bales = inventory.view_bales()
    if len(bales) == 0:
        print("No bales in stock.")
        return
    for bale in bales:
        print(f"Bale ID: {bale.bale_id}, Category: {bale.category}, Grade: {bale.grade}, Purchase Price: {change_currency(bale.purchase_price)}, Minimum Selling Price: {change_currency(bale.cut_losses())}")
        
        
def getbale_information(inventory):
   
    print("Look for Bale by ID")
    bale_id = input("Enter Bale ID to search: ")
    bale = inventory.search_bale(bale_id)
    if bale == 0:
        print("Bale not found in stock.")
    else:
        print(f"Bale ID: {bale.bale_id}, Category: {bale.category}, Grade: {bale.grade}, Purchase Price: {change_currency(bale.purchase_price)}, Minimum Selling Price: {change_currency(bale.cut_losses())}")
        

def see_bale(inventory):
    
    print("Bale Stock Report")
    print(f"Total number of bales in stock: {len(inventory.bales)}")
    print(f"Total values of bales in stock: {change_currency(inventory.calculate_totalvalues())}")
    print(f"Total number of sold bales: {len(inventory.sold_bales)}")
    
    
def main():
   
    inventory = Inventory()
    
    bale1 = Bale("B001", "Shirts", "Grade B",500.0)
    bale2 = Bale("B002", "Dresses", "Grade B",200.0)
    bale3 = Bale("B003", "Shoes", "First Selection ",400.0) 
    
    inventory.addnew_bale(bale1)
    inventory.addnew_bale(bale2)
    inventory.addnew_bale(bale3)
    
    
    
    
    while True:
        display_menu()
        choice = input("Enter your choice(1/2/3/4/5/6): ")
        if choice == "1":
            increase(inventory)
        elif choice == "2":
            decrease(inventory)
        elif choice == "3":
            view_all_(inventory)
        elif choice == "4":
            getbale_information(inventory)
        elif choice == "5":
            see_bale(inventory)
            print("This is the bale stock report") 
        elif choice == "6":
            print("Exiting system. Thank you for using the Kantamanto Bale Management System")
            break
        else:
            print("Invalid choice. Please try again")
            
if __name__ == "__main__":
    main()      
    
        
        
    
    