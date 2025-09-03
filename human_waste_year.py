import csv
from collections import Counter
from datetime import datetime

INPUT_CSV = 'human_waste.csv'
OUTPUT_CSV = 'human_waste_by_year.csv'

year_counts = Counter()

with open(INPUT_CSV, newline='', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        timestamp_str = row.get('DATETIMEINIT', '').strip()
        
        try:
            # Parse the timestamp (format: MM/DD/YYYY HH:MM:SS AM/PM)
            dt = datetime.strptime(timestamp_str, '%m/%d/%Y %I:%M:%S %p')
            year = dt.year
            year_counts[year] += 1
        except (ValueError, AttributeError):
            # Skip rows with invalid timestamps
            continue

# Write counts to CSV
with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(['Year', 'Waste_Count'])
    for year, count in sorted(year_counts.items()):  # Sort by year ascending
        writer.writerow([year, count])

# Print highest and lowest
if year_counts:
    highest = max(year_counts.items(), key=lambda x: x[1])
    lowest = min(year_counts.items(), key=lambda x: x[1])
    print(f'Year with most reports: {highest[0]} ({highest[1]})')
    print(f'Year with fewest reports: {lowest[0]} ({lowest[1]})')
else:
    print('No valid timestamp data found.')