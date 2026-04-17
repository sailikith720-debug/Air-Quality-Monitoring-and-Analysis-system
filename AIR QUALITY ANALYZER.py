import csv
import numpy as np
import matplotlib.pyplot as plt

# ---------------- DATA STORAGE ----------------
records = []

# ---------------- INPUT MODULE ----------------
def get_data():
    try:
        co2 = float(input("Enter CO2 level: "))
        pm25 = float(input("Enter PM2.5 level: "))
        return {"co2": co2, "pm25": pm25}
    except ValueError:
        print("Invalid input! Enter numbers only.")
        return None

# ---------------- STORAGE MODULE ----------------
def add_record(data):
    if data:
        records.append(data)

def get_records():
    return records

def clear_records():
    global records
    records = []

# ---------------- PROCESSING MODULE ----------------
def check_air_quality(pm25):
    if pm25 > 100:
        return "Unhealthy"
    elif pm25 > 50:
        return "Moderate"
    else:
        return "Good"

# ---------------- FILE MODULE ----------------
def save_data():
    with open("data.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["CO2", "PM2.5"])
        for r in records:
            writer.writerow([r["co2"], r["pm25"]])
    print("Data saved.")

def load_data():
    try:
        with open("data.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append({
                    "co2": float(row["CO2"]),
                    "pm25": float(row["PM2.5"])
                })
        print("Previous data loaded.")
    except FileNotFoundError:
        print("No previous data found.")

# ---------------- ANALYSIS MODULE ----------------
def analyze():
    if not records:
        print("No data to analyze.")
        return

    pm25_values = [r["pm25"] for r in records]

    print("Average PM2.5:", np.mean(pm25_values))
    print("Maximum PM2.5:", np.max(pm25_values))
    print("Minimum PM2.5:", np.min(pm25_values))

# ---------------- VISUALIZATION MODULE ----------------
def plot_data():
    if not records:
        print("No data to plot.")
        return

    pm25 = [r["pm25"] for r in records]
    days = list(range(1, len(pm25) + 1))

    plt.plot(days, pm25)
    plt.xlabel("Days")
    plt.ylabel("PM2.5")
    plt.title("Air Quality Trend")
    plt.grid()
    plt.show()

# ---------------- MAIN PROGRAM ----------------
def main():
    load_data()

    while True:
        print("\n===== AIR QUALITY MONITOR =====")
        print("1. Add Data")
        print("2. View Data")
        print("3. Save Data")
        print("4. Analyze Data")
        print("5. Show Graph")
        print("6. Clear Data")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            data = get_data()
            add_record(data)

        elif choice == '2':
            if not records:
                print("No data available.")
            else:
                for r in records:
                    status = check_air_quality(r["pm25"])
                    print(f"CO2: {r['co2']}, PM2.5: {r['pm25']} → {status}")

        elif choice == '3':
            save_data()

        elif choice == '4':
            analyze()

        elif choice == '5':
            plot_data()

        elif choice == '6':
            clear_records()
            print("All data cleared.")

        elif choice == '7':
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")

# Run program
main()