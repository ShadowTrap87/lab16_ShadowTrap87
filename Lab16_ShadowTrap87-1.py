"""
Program Name: Ohio Unemployment Rate Plotter
Author: Kennett Aguilar-Zaldana
Purpose: Reads and parses Ohio's monthly unemployment CSV data and plots 
it as a time-series line chart.
Starter Code: None
Date: 05/10/26
"""

from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime

path = Path('OHUR (1).csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Parse dates and unemployment rates
dates = []
unemp_rates = []

for row in reader:
    try:
        current_date = datetime.strptime(row[0], '%Y-%m-%d')
        rate = float(row[1])
    except ValueError as e:
        print(f'Skipped row due to error: {e}')
    else:
        dates.append(current_date)
        unemp_rates.append(rate)

# Plot data
plt.style.use('dark_background')
figure, graph = plt.subplots(figsize=(12, 5))

graph.plot(dates, unemp_rates, color='red', linewidth=1.2)
graph.fill_between(dates, unemp_rates, alpha=0.25, color='red')

graph.set_title('Ohio Unemployment (by Month): 1976 - 2022', fontsize=20)
graph.set_xlabel('Date', fontsize=14)
graph.set_ylabel('Unemployment Rate', fontsize=14)
figure.autofmt_xdate()

# Save plot
plt.tight_layout()
plt.savefig('ohio_unemployment.png')