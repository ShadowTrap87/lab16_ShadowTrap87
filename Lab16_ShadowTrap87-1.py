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

path = Path('OHUR (1).csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)