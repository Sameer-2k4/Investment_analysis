# analysis.py

def revenue_growth(revenue):
    return ((revenue[-1] - revenue[0]) / revenue[0]) * 100

def profit_margin(profit, revenue):
    return (profit / revenue[-1]) * 100

def pe_ratio(price, eps):
    return price / eps

def analyze_company(name, data):
    growth = revenue_growth(data["revenue"])
    margin = profit_margin(data["profit"], data["revenue"])
    pe = pe_ratio(data["price"], data["eps"])

    return {
        "name": name,
        "growth": round(growth, 2),
        "margin": round(margin, 2),
        "pe": round(pe, 2)
    }