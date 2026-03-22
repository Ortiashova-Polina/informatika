money_capital = 20_000
salary = 5_000
spend = 6_000
increase = 0.05
budget = money_capital
count = 0
current_spend = spend

while True:
    budget = money_capital + salary
    if budget < current_spend:
        break
    count += 1
    money_capital = budget - current_spend
    current_spend = current_spend * (1 + increase)
print("Количество месяцев, которое можно протянуть без долгов:", count)
