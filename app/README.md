# GameDayDB - Premier League Player Stats with MongoDB

A Python project that fetches Premier League teams, standings, and player data from the [Football-Data.org API](https://www.football-data.org/) and stores it in MongoDB. Users can then search for players to see their stats and team info.

---

## Features

- Fetch all Premier League teams and print their info.
- Display Premier League standings.
- Fetch player squads for each team and store in MongoDB.
- Search for a player by exact name to retrieve their stats.
- Uses `.env` for API keys and MongoDB URI.

---

## Setup

1. Clone the repository
   ```bash
   git clone https://github.com/ShyamSPo/football-api-project.git
   cd football-api-project

2. Create a virtual environment and install dependencies:

    python -m venv env
    env\Scripts\activate   # Windows
    source env/bin/activate  # macOS/Linux
    pip install -r requirements.txt


3. Add a .env file with:

    FOOTBALL_DATA_API_KEY=<your_api_key>
    MONGO_URI=<your_mongodb_uri>


4. Run the script:

    python fetch.py

-------
Dependencies:

requests
pymongo
python-dotenv


------





