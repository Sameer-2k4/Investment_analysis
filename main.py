# main.py

from data import companies
from analysis import analyze_company
from recommendation import recommend

def main():
    hul = analyze_company("HUL", companies["HUL"])
    dabur = analyze_company("Dabur", companies["Dabur"])

    print("\n COMPANY ANALYSIS\n")

    for company in [hul, dabur]:
        print(f"--- {company['name']} ---")
        print(f"Revenue Growth: {company['growth']}%")
        print(f"Profit Margin: {company['margin']}%")
        print(f"P/E Ratio: {company['pe']}\n")

    best = recommend(hul, dabur)

    print(" FINAL RECOMMENDATION:")
    print(f" Invest in: {best}")

if __name__ == "__main__":
    main()