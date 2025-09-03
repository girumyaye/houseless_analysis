import csv
from collections import Counter
import re
import pandas as pd

INPUT_CSV = 'human_waste.csv'
OUTPUT_CSV = 'human_waste_by_district.csv'

district_counts = Counter()

with open(INPUT_CSV, newline='', encoding='utf-8') as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        district = row.get('COUNCILDISTRICT', '').strip()
        # Extract just the number from "CCD1", "CCD2", etc.
        match = re.search(r'CCD(\d+)', district, re.IGNORECASE)
        if match:
            district_number = match.group(1)
            district_counts[district_number] += 1

# Write counts to CSV
with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(['District', 'Waste_Count'])
    for district, count in district_counts.most_common():
        writer.writerow([district, count])

# Print highest and lowest
if district_counts:
    highest = district_counts.most_common(1)[0]
    lowest = min(district_counts.items(), key=lambda x: x[1])
    print(f'Highest crime rate: {highest[0]} ({highest[1]})')
    print(f'Lowest crime rate: {lowest[0]} ({lowest[1]})')
else:
    print('No valid district data found.')


merged_df = pd.merge(waste_counts, homeless_df, on='year', how='inner')