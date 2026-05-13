import requests
import pandas as pd

def pythagorean_expectation(R,RA):
    return (R**1.83 / (R**1.83 + RA**1.83))

# Call MLB Stats API
url = "https://statsapi.mlb.com/api/v1/standings?leagueId=103,104&season=2024&standingsTypes=regularSeason"
response = requests.get(url)

# Check if request was successful
#print(f"Status code: {response.status_code}")

# Parse JSON response
data =response.json()

# Check top-level structure
#print(f"Top-level keys: {data.keys()}")

records = data['records']

# Check how many divisions we have
#print(f"Number of divisions: {len(records)}")

# Structure of the first division
#print(f"First divsion keys: {records[1].keys()}")

#print(f"Team records: {records[0]['teamRecords'][0].keys()}")

rows = []

for division in records:
    for team in division ['teamRecords']:
        rows.append({
            'team': team['team']['name'],
            'runsScored': team['runsScored'],
            'runsAllowed': team['runsAllowed'],
            'winningPercentage': team['winningPercentage']
        })
        
df = pd.DataFrame(rows)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

df['pythagorean_wpct'] = df.apply(lambda row: pythagorean_expectation(row['runsScored'], row['runsAllowed']), axis=1)
df['winningPercentage'] = df['winningPercentage'].astype(float)
df['luck_factor'] = df['winningPercentage'] - df['pythagorean_wpct']

print(df[['team', 'winningPercentage', 'pythagorean_wpct', 'luck_factor']].sort_values('luck_factor', ascending=False))

