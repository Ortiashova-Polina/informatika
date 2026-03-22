salary = 5_000
spend = 6_000
months = 10
increase = 0.03

money_capital = 0
current_spend = spend
for _ in range(months):
    delta = current_spend - salary
    current_spend = current_spend * (1 + increase)
    money_capital += delta
money_capital = round(money_capital)
print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)
