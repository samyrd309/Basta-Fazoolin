# Bussiness class
class Business: 
    def __init__(self, name, francises):
        self.name = name
        self.franchises = francises

# Franchis class
class Franchise:
    def __init__(self, address, menus):
        self.address = address
        self.menus = menus

    def __repr__(self):
        return "Franchise located at: {}".format(self.address)

    def aviable_menus(self, time):
        return [menu for menu in self.menus if menu.start_time <= time <= menu.end_time]
    
class Menu:
    def __init__(self, name, items, start_time, end_time):
        self.name = name
        self.items = items
        self.start_time = start_time
        self.end_time = end_time

    def __repr__(self):
        def convert_time(military_hour):
            hour = military_hour // 100
            suffix = "am" if hour < 12 else "pm"
            display_hour = hour % 12
            if display_hour == 0: display_hour = 12
            return "{}{}".format(display_hour, suffix)
        
        start_time = convert_time(self.start_time)
        end_time = convert_time(self.end_time)

        # Encabezado centrado
        header = "\n{:=^60}\n".format(f" {self.name.upper()} MENU ")

        # Horario 
        times = "{:^60}\n".format(f"Disponible: {start_time} - {end_time}")

        # Separador
        separator = "{:-^60}\n".format("")
        menu_items = ""

        #Lista de platos
        for item, price in self.items.items():
            menu_items += "{:.<50} ${:>7.2f}\n".format(item.title(), price)

        footer = "{:=^60}\n".format("")

        return header + times + separator + menu_items + footer
    
    def calculate_bill(self, purchased_items):
        return sum(self.items.get(item, 0) for item in purchased_items)
    
    def print_recipt(self, purchased_items):
        print("\n{:-^60}\n".format(f" {self.name.upper()} MENU RECIPT"))
    
        for item in purchased_items:
          if item in self.items:
            print("{:<45} ${:>10.2f}".format(item, self.items[item]))

        total = self.calculate_bill(purchased_items)

        print("-" * 60)
        print("{:<45} ${:>10.2f}".format("TOTAL", total))