 #* POPULATION DATA VISUALIZER FROM CSV FILE

#? Showing Loading Text

print("Loading Program, Please Wait...")

#? Importing Libraries 

import os
import pandas as pd
import matplotlib.pyplot as plt
import random


#? Loading File

def load_data(filename):
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, filename)

    try:
        data = pd.read_csv(path, header=None, usecols=[0, 1, 2],        #! Exception Handling
                           names=["City", "Year", "Population"])
    except Exception as e:
        print(f"Could not read {filename}")
        return pd.DataFrame()

    data["City"] = data["City"].str.strip()
    data["Year"] = pd.to_numeric(data["Year"], errors="coerce")
    data["Population"] = pd.to_numeric(data["Population"], errors="coerce")

    data = data.dropna()
    data = data[(data["City"] != "") & (data["Year"] > 0) & (data["Population"] > 0)]
    data = data.astype({"Year": int, "Population": int})

    return data.drop_duplicates().sort_values(["City", "Year"])


#? Calculating Growth of Cities

def calculate(data):
    first = data.groupby("City")["Population"].first()
    last = data.groupby("City")["Population"].last()
    growth = (last - first) / first * 100
    return last, growth


#? For Summary

def show_summary(data):
    last, growth = calculate(data)

    print(f"Total population: {last.sum()}")
    print(f"Largest city: {last.idxmax()} ({last.max()})")

    if data["Year"].nunique() < 2:
        print("Growth can't be worked out with only one year of data.")
        return

    fastest = growth.idxmax()
    print(f"Fastest growing city: {fastest} ({growth[fastest]:+.2f}%)")


#? For Showing Charts

def show_charts(data):
    if data["Year"].nunique() < 2:
        print("Growth can't be worked out with only one year of data.")
        return

    _, growth = calculate(data)                     #! Getting value for growth

    for city, value in growth.items():
        print(f"{city}: {value:+.2f}%")

    palette = list(plt.cm.tab20.colors)      #& For Random Colors
    colors = random.sample(palette, len(growth)) if len(growth) <= 20 \
        else random.choices(palette, k=len(growth))

    plt.figure()
    plt.bar(growth.index, growth.values, color=colors)
    plt.title("Population Growth by City")
    plt.xlabel("City")
    plt.ylabel("Growth in %")
    plt.xticks(rotation=45, ha="right")          #& Rotating long city names
    plt.tight_layout()

    plt.figure(figsize=(10, 6))
    years = sorted(data["Year"].unique())
    marker = "o" if len(years) <= 15 else None         #& No dots when there are many years
    for i, city in enumerate(data["City"].unique()):
        rows = data[data["City"] == city]
        plt.plot(rows["Year"], rows["Population"], marker=marker, label=city,
                 color=palette[i % len(palette)])
    plt.title("Population Trend")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.ticklabel_format(style="plain", axis="y")
    step = max(1, len(years) // 10)               #& Max ~10 year labels for big files
    plt.xticks(years[::step], rotation=45)
    plt.legend(fontsize="small", loc="upper left", bbox_to_anchor=(1, 1))
    plt.tight_layout()

    plt.show()


#? Short Form of Big Numbers (12500000 -> 12.50 M)

def format_number(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f} M"
    if n >= 1_000:
        return f"{n / 1_000:.1f} K"
    return str(n)


#? KPI Dashboard (KPI Cards + Top Cities Chart + Population Share)

def show_kpi_dashboard(data):
    last, growth = calculate(data)
    years = sorted(data["Year"].unique())

    if len(years) >= 2:                                   #! Growth needs 2+ years
        fastest = growth.idxmax()
        fastest_text = f"{fastest}\n{growth[fastest]:+.2f}%"
        average_text = f"{growth.mean():+.2f}%"
    else:
        fastest_text = "N/A"
        average_text = "N/A"

    kpis = [
        ("Total Population", format_number(last.sum())),
        ("Number of Cities", str(len(last))),
        ("Largest City", f"{last.idxmax()}\n{format_number(last.max())}"),
        ("Fastest Growing", fastest_text),
        ("Average Growth", average_text),
    ]

    fig = plt.figure(figsize=(14, 8))
    fig.suptitle(f"Population KPI Dashboard ({years[0]} - {years[-1]})",
                 fontsize=16, fontweight="bold")
    grid = fig.add_gridspec(2, len(kpis), height_ratios=[1, 3])

    for i, (title, value) in enumerate(kpis):              #& KPI Cards
        card = fig.add_subplot(grid[0, i])
        card.set_facecolor("#e8f1fb")
        card.set_xticks([])
        card.set_yticks([])
        card.text(0.5, 0.78, title, ha="center", va="center",
                  fontsize=11, color="dimgray")
        card.text(0.5, 0.38, value, ha="center", va="center",
                  fontsize=14, fontweight="bold", color="navy")

    top = last.sort_values(ascending=False).head(10)       #& Top 10 Cities Bar
    bar = fig.add_subplot(grid[1, :3])
    bar.barh(top.index[::-1], top.values[::-1], color="steelblue")
    for i, value in enumerate(top.values[::-1]):
        bar.text(value, i, " " + format_number(value), va="center", fontsize=9)
    bar.set_xlim(0, top.max() * 1.2)
    bar.ticklabel_format(style="plain", axis="x")
    bar.set_title("Top 10 Cities by Latest Population")
    bar.set_xlabel("Population")

    share = last.sort_values(ascending=False)              #& Population Share Pie
    if len(share) > 5:
        others = pd.Series({"Others": share.iloc[5:].sum()})
        share = pd.concat([share.head(5), others])
    pie = fig.add_subplot(grid[1, 3:])
    pie.pie(share.values, labels=share.index, autopct="%1.1f%%", startangle=90)
    pie.set_title("Share of Total Population")

    fig.tight_layout(rect=[0, 0, 1, 0.94])
    plt.show()


#? This is The Main Section Where We Get User Input and Showing Menu

def main():
    name = input("Enter CSV File Name: ").strip()
    data = load_data(name)

    if data.empty:                              #! Checking if data is empty
        print("No valid data found...!")
        return

    while True:
        print("1. Summary")
        print("2. Growth and charts")
        print("3. KPI Dashboard")
        print("4. Exit")
        choice = input("Choose option: ").strip()

        if choice == "1":
            show_summary(data)
        elif choice == "2":
            show_charts(data)
        elif choice == "3":
            show_kpi_dashboard(data)
        elif choice == "4":
            print("GoodBye..!  :)")
            break
        else:
            print("Invalid option...! Please enter 1, 2, 3 or 4.")


#! Checking If The Modules Are Imported Form Another File

if __name__ == "__main__":
    main()