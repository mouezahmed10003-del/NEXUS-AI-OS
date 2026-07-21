def calculate_profit(cost, selling_price):
    profit = selling_price - cost
    margin = (profit / selling_price) * 100

    return profit, round(margin, 2)