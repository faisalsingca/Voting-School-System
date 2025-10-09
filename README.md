[README.md](https://github.com/user-attachments/files/22795357/README.md)
School Voting System (PyQt6 + SQLite)

A simple elegant School Voting System built with PyQt6 and SQLite3.  
It allows students to vote, admins to manage candidates and view results in a bar graph chart.

Project Structure

 SchoolVotingSystem
├── main.py
├── MainWindow.py
├── admin_panel.py
├── voter_panel.py
├── results_panel.py
├── database.py
├── styles.py
├── fiasaaaaaaaaaaaaaaaaaal_um_logo.png
└── school_voting_system.db

#Installation and Setup

Requirements
Make sure Python and PyQt6 are installed.

pip install PyQt6 PyQt6-Charts

Run the App
Run the main file to start the system:
python main.py


Features Overview

Main Window
- Acts as the home screen with three main buttons:
  - Admin – Opens the admin login panel.
  - Vote – Opens the voting panel.
  - View Results – Displays the election results.
- Shows a background image (`fiasaaaaaaaaaaaaaaaaaal_um_logo.png`) or a fallback background color.
- Uses a simple admin login system:
  python
  ADMIN_USERNAME = "asd"
  ADMIN_PASSWORD = "asd123"
  
Admin Panel
Accessible only by admin credentials.

Functions:
- Add new candidates by position (President, Vice President, Secretary)
- Delete existing candidates
- View all votes cast, including timestamps and voter names
- Return to home screen

Tabs included:
1. Add Candidate
2. Delete Candidate
3. View Votes

Voter Panel 
For students to cast their votes.

Features:
- Enter voter’s name (unique per voter)
- Choose one candidate per position:
  - President  
  - Vice President  
  - Secretary
- Prevents double voting (checks by voter name)
- Records timestamp automatically
- Confirms successful vote submission

Results Panel
Displays the live vote results.

Features:
- Shows bar graph results using PyQt6.QtCharts
- Tallies votes for each candidate and position
- Displays both visual chart and text summary
- “Back to Home” button to return to the main screen

Database Manager
Handles all data storage via SQLite.

Tables Created:
- candidates (position, name)
- votes (voter_name, president, vice_president, secretary, timestamp)

Key Functions:
- add_candidate(position, name)
- delete_candidate(position, name)
- get_candidates()
- save_vote(voter_name, president, vice_president, secretary)
- get_all_votes()

Database file:  
school_voting_system.db (created automatically)



Stylesheet
Defines a consistent blue-themed gradient design for all windows.

Applies styles for:
- QPushButton
- QLineEdit
- QComboBox
- QTabWidget
- QListWidget

Example gradient:
css
background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
    stop:0 #0f2027, stop:0.5 #203a43, stop:1 #2c5364);


How It All Connects

main.py
 └── MainWindow (LoginWindow)
       ├── Admin - AdminPanel (admin_panel.py)
       ├── Vote - VoterPanel (voter_panel.py)
       ├── View Results - ResultsPanel (results_panel.py)

All panels share the same database connection (DatabaseManager) for smooth data handling.

