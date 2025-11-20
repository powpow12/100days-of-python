from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

machine = CoffeeMaker()
menu = Menu()
money = MoneyMachine()


machine_on = True

while machine_on:
    drink = input(f"What would you like? ({menu.get_items()}):")
    if drink == 'off':
        machine_on = False
        continue
    elif drink == 'report':
        machine.report()
        money.report()
        continue
    elif menu.find_drink(drink) is None:
        continue
    else:
        if machine.is_resource_sufficient(menu.find_drink(drink)):
            cost = menu.find_drink(drink).cost
            if money.make_payment(cost):
                machine.make_coffee(menu.find_drink(drink))

