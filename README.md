# Baseball Stats App

A baseball statistics application that allows users to search for MLB players by name and view their career and season-by-season batting statistics.

The app uses the **pybaseball** Python library to retrieve player information and statistics from baseball data sources.

## Features

* 🔎 Search for MLB players by first and last name
* 📊 View career batting statistics
* 📅 View season-by-season batting statistics
* ⚾ Display common batting statistics, including:

  * Games Played (G)
  * Plate Appearances (PA)
  * At Bats (AB)
  * Runs (R)
  * Hits (H)
  * Home Runs (HR)
  * Runs Batted In (RBI)
  * Walks (BB)
  * Strikeouts (SO)
  * Batting Average (BA)
  * On-Base Percentage (OBP)
  * Slugging Percentage (SLG)
  * On-Base Plus Slugging (OPS)
* 🆔 Display MLB and Baseball Reference player IDs
* 💾 Uses pybaseball caching to reduce repeated data requests

## Technologies Used

* Python
* pybaseball
* Pandas
* React

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/baseball-stats-app.git
cd baseball-stats-app
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install pybaseball
```

## Running the Application

Run the Python application:

```bash
python webScrape.py
```

You will be prompted to enter an MLB player's name:

```text
Enter a player's name: Chipper Jones
```

The application will search for the player and display their career statistics followed by their statistics for each season.

## Example

```text
Enter a player's name: Chipper Jones

Chipper Jones
MLBAM ID: 114755 | Baseball Reference ID: jonesch01

Career Totals

G      2499
PA     ...
AB     ...
R      ...
H      ...
HR     ...
RBI    ...
BB     ...
SO     ...
BA     ...
OBP    ...
SLG    ...
OPS    ...

Season-by-Season

1995
G      ...
PA     ...
AB     ...
...

1996
G      ...
PA     ...
AB     ...
...
```

## How It Works

The application uses `playerid_lookup()` from **pybaseball** to find the requested player.

After finding the player, the application retrieves their Baseball Reference ID and uses `get_splits()` to retrieve their statistics.

The process is:

```text
User enters player name
        ↓
Parse first and last name
        ↓
Search for player
        ↓
Retrieve player IDs
        ↓
Retrieve career statistics
        ↓
Retrieve individual seasons
        ↓
Display statistics
```

## Error Handling

The application handles several potential problems, including:

* Player cannot be found
* Invalid name input
* Missing statistics for a particular season
* Errors while retrieving statistics

For example:

```text
Enter a player's name: John Smith

No player found for John Smith
```

## Future Improvements

Some planned improvements for the project include:

* [ ] Finish the React frontend
* [ ] Display statistics in tables instead of the terminal
* [ ] Add player headshots and team information
* [ ] Add advanced statistics
* [ ] Allow users to compare multiple players
* [ ] Add pitching statistics
* [ ] Add fielding statistics
* [ ] Create a REST API connecting the Python backend to the React frontend
* [ ] Add player autocomplete/search suggestions
* [ ] Improve handling of players with the same name

## Project Structure

### Current Working Structure

```text
baseball-stats-app/
│
├── webScrape.py
├── README.md
│
└── venv/
```

### Planned Full-Stack Structure

As the project grows into a full-stack application, the structure could become:

```text
baseball-stats-app/
│
├── backend/
│   ├── main.py
│   ├── api/
│   └── services/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── requirements.txt
└── README.md
```

## Goal

The goal of this project is to create an easy-to-use baseball statistics application while practicing **Python and React**.

## License

This project is for educational and portfolio purposes.
