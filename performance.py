import csv
import os

def save_performance(results):
    os.makedirs("results", exist_ok=True)

    with open("results/performance.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Algorithm", "Execution Time (seconds)"])
        writer.writerows(results)

    print("Performance results saved in results/performance.csv")
    print("Chart generation temporarily disabled.")
