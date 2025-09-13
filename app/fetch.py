import os
import requests
from dotenv import load_dotenv
from pymongo import MongoClient

# Load the .env file
load_dotenv()

# Connect to MongoDB
MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise Exception("MongoDB URI not found in .env file!")

client = MongoClient(MONGO_URI)
db = client["football_db"]              
players_collection = db["players"] 


# Get the API key from environment
API_KEY = os.getenv("FOOTBALL_DATA_API_KEY")
if not API_KEY:
    raise Exception("API key not found in .env file!")

# API settings
BASE_URL = "https://api.football-data.org/v4"
COMPETITION_CODE = "PL"  # Premier League
HEADERS = {"X-Auth-Token": API_KEY}

# Different Things we can do with this API
def get_teams(competition_code):
    url = f"{BASE_URL}/competitions/{competition_code}/teams"
    response = requests.get(url, headers=HEADERS)

    print(f"Request status: {response.status_code}")
    if response.status_code != 200:
        print("Error:", response.text)
        return []

    data = response.json()
    return data.get("teams", [])

def get_standings(competition_code):
    url = f"{BASE_URL}/competitions/{competition_code}/standings"
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print("Error:", response.text)
        return []

    data = response.json()
    return data.get("standings", [])

def get_players(team_id):
    url = f"{BASE_URL}/teams/{team_id}"
    response = requests.get(url, headers=HEADERS)
    
    if response.status_code != 200:
        print("Error fetching team:", response.status_code, response.text)
        return []

    data = response.json()
    return data.get("squad", [])

def store_all_players(teams):
    all_players = []
    for team in teams:
        team_id = team["id"]
        team_name = team["name"]
        print(f"Fetching players from {team_name}...")
        squad = get_players(team_id)
        for player in squad:
            player["team"] = team_name  # add team info
        all_players.extend(squad)

    if all_players:
        players_collection.delete_many({})  # clear old data
        players_collection.insert_many(all_players)
        print(f"Inserted {len(all_players)} players into MongoDB.")

def find_player(name):
    player = players_collection.find_one(
        {"name": name},   
        {"_id": 0}        
    )
    return player


# Run
# Call the different actions written

# --- Get Current Premier League Teams ---
teams = get_teams(COMPETITION_CODE)

print(f"\nPremier League Teams ({len(teams)} total):")
for team in teams:
    print(f"- {team['name']} (Founded: {team.get('founded', 'N/A')})")

# --- Get Current Season Standings ---
standings = get_standings(COMPETITION_CODE)

print("\nPremier League Standings:")
for table in standings:
    if table.get("type") == "TOTAL":
        for pos in table["table"]:
            team_name = pos["team"]["name"]
            points = pos["points"]
            print(f"{pos['position']}. {team_name} - {points} pts")


store_all_players(teams)

# --- Search for a player ---
search_name = input("Search Player (exact match): ")
player_data = find_player(search_name)

if player_data:
    print("\nPlayer found:")
    for key, value in player_data.items():
        print(f"{key}: {value}")
else:
    print("Player not found in database.")
