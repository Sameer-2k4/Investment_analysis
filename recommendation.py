# recommendation.py

def recommend(c1, c2):
    score1 = 0
    score2 = 0

    # Growth comparison
    if c1["growth"] > c2["growth"]:
        score1 += 1
    else:
        score2 += 1

    # Margin comparison
    if c1["margin"] > c2["margin"]:
        score1 += 1
    else:
        score2 += 1

    # Lower PE is better (value)
    if c1["pe"] < c2["pe"]:
        score1 += 1
    else:
        score2 += 1

    if score1 > score2:
        return c1["name"]
    else:
        return c2["name"]