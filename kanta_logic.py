class Bale:
    def __init__(self, bale_id, category, grade, purchase_price):
        self.bale_id = bale_id
        self.category = category
        self.grade = grade
        self.purchase_price = purchase_price
        
        
    def cut_losses(self):
        minimum_price = self.purchase_price 
        minimum_price += (self.purchase_price * 0.20)
        return minimum_price

    
    
class Inventory:
    def __init__(self):
        self.bales = []
        self.sold_bales = []
        
    def addnew_bale(self, bale):
        self.bales.append(bale)
        
        
    def sell_bale(self, bale_id):
        found = 0
        for bale in self.bales:
            if bale.bale_id == bale_id:
                self.sold_bales.append(bale)
                self.bales.remove(bale)
                found = 1 
        return found
    
    def search_bale(self, bale_id):
        result = 0
        for bale in self.bales:
            if bale.bale_id == bale_id:
                result = bale
                break
        return result
    
    def view_bales(self):
        return self.bales
    
    
    
    def calculate_totalvalues(self):
        total = 0
        for bale in self.bales:
            total += bale.cut_losses()
        return total    
        