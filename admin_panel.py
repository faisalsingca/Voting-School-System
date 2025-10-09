
from PyQt6.QtWidgets import *
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from styles import style


class AdminPanel(QWidget):
    def __init__(self, db):
        super().__init__()
        self.setWindowTitle("Admin Panel")
        self.showMaximized()
        self.setStyleSheet(style)
        self.db = db #this db has a value of class datamanager in database file, it use paramater to call
        self.candidates_by_position = self.db.get_candidates()#get the return of get candidates

        # Main title
        title = QLabel("Admin Dashboard")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white; padding: 20px;")

        # ADD CANDIDATE tab and layout vertical
        add_tab = QWidget()
        add_layout = QVBoxLayout()

        #first page

        #label
        add_title = QLabel("Add New Candidate")
        add_title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        add_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        add_title.setStyleSheet("color: white; padding: 10px;")
        #combo box
        self.position = QComboBox()
        self.position.addItems(["President", "Vice President", "Secretary"])
        self.position.setStyleSheet("margin: 10px;")
        #input
        self.new_candidate = QLineEdit()
        self.new_candidate.setPlaceholderText("Enter candidate name...")
        self.new_candidate.setStyleSheet("margin: 10px;")
        #btn
        add_btn = QPushButton("Add Candidate")
        add_btn.setStyleSheet("margin: 10px;")
        #add in layout
        add_layout.addWidget(add_title)
        add_layout.addWidget(QLabel("Position:"))
        add_layout.addWidget(self.position)
        add_layout.addWidget(QLabel("Candidate Name:"))
        add_layout.addWidget(self.new_candidate)
        add_layout.addWidget(add_btn)
        add_layout.addStretch()
        add_tab.setLayout(add_layout)

        # Btn action
        add_btn.clicked.connect(self.add_candidate)

        # DELETE CANDIDATE tab
        delete_tab = QWidget()
        delete_layout = QVBoxLayout()
        #label
        delete_title = QLabel(" Delete Candidate")
        delete_title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        delete_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        delete_title.setStyleSheet("color: white; padding: 10px;")
        #combo box
        self.position_box = QComboBox()
        self.position_box.addItems(["President", "Vice President", "Secretary"])
        self.position_box.setStyleSheet("margin: 10px;")
        self.delete_box = QComboBox()
        self.update_box()#call the updatebox function
        self.delete_box.setStyleSheet("margin: 10px;")
        #delete btn
        delete_btn = QPushButton(" Delete Candidate")
        delete_btn.setStyleSheet("background-color: #ff6b6b; margin: 10px;")
        delete_btn.clicked.connect(self.delete_candidate)#call the delete candidate def function
        #add in delete layout
        delete_layout.addWidget(delete_title)
        delete_layout.addWidget(QLabel("Position:"))
        delete_layout.addWidget(self.position_box)
        delete_layout.addWidget(QLabel("Candidate:"))
        delete_layout.addWidget(self.delete_box)
        delete_layout.addWidget(delete_btn)
        delete_layout.addStretch()
        delete_tab.setLayout(delete_layout)

        # VIEW VOTES tab
        view_tab = QWidget()
        view_layout = QVBoxLayout()
        #label
        view_title = QLabel(" View Votes")
        view_title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        view_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        view_title.setStyleSheet("color: white; padding: 10px;")

        self.vote_list = QListWidget()
        self.refresh_votes()#call the refresh votes def function

        #label
        total_votes_label = QLabel(f" Total Votes: {self.vote_list.count()}")#it counts inside the qlistwidget
        total_votes_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        total_votes_label.setStyleSheet("color: #00c6ff; padding: 10px;")
        #btn
        refresh_btn = QPushButton(" Refresh Votes")
        refresh_btn.clicked.connect(self.refresh_votes)
        #add in view layout
        view_layout.addWidget(view_title)
        view_layout.addWidget(total_votes_label)
        view_layout.addWidget(QLabel("Voting History:"))
        view_layout.addWidget(self.vote_list)
        view_layout.addWidget(refresh_btn)
        view_tab.setLayout(view_layout)

        # Tabs
        tabs = QTabWidget()
        tabs.addTab(add_tab, " Add Candidate")
        tabs.addTab(delete_tab, "️ Delete Candidate")
        tabs.addTab(view_tab, " View Votes")

        # Back button
        back_btn = QPushButton(" Back to Home")
        back_btn.setStyleSheet(style)

        # Main layout
        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(tabs)
        layout.addWidget(back_btn)
        self.setLayout(layout)

        back_btn.clicked.connect(self.go_back)
        self.position_box.currentIndexChanged.connect(self.update_box)#current idx is like a signal on what is the current txt

    def refresh_votes(self):
        self.vote_list.clear()
        # Now get 5 values: voter_name, president, vice_president, secretary, timestamp
        for voter, pres, vice, sec, timestamp in self.db.get_all_votes():
            vote_str = f" {voter} |  President: {pres} | VP: {vice} | Secretary: {sec} |  {timestamp}"
            self.vote_list.addItem(vote_str)#ADD TO QLIST

    def go_back(self):
        from MainWindow import LoginWindow
        self.login = LoginWindow()
        self.login.show()
        self.close()

    def update_box(self):# this function is the most usage for update
        position = self.position_box.currentText()#get the current txt like president etc..
        self.delete_box.clear()#clear the combo box
        self.delete_box.addItems(self.candidates_by_position.get(position, []))#get candidates position in get candidates in database

    def add_candidate(self):
        position = self.position.currentText()
        name = self.new_candidate.text().strip()
        if name and name not in self.candidates_by_position.get(position, []):#check the name if its already candidate in other position
            self.db.add_candidate(position, name)#add candidate ,calling the database file in add candidate with parameters
            self.candidates_by_position = self.db.get_candidates()#also get the candidates here
            self.update_box()#update the box
            QMessageBox.information(self, " Success", f"Candidate '{name}' added to {position}!")
            self.new_candidate.clear()#clear the line edit
        else:
            QMessageBox.warning(self, " Error", "Name is empty or already exists.")

    def delete_candidate(self):
        position = self.position_box.currentText()
        name = self.delete_box.currentText()
        if name in self.candidates_by_position.get(position, []):
            reply = QMessageBox.question(self, "Confirm Delete",
                                         f"Are you sure you want to delete '{name}' from {position}?",
                                         QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.db.delete_candidate(position, name)
                self.candidates_by_position = self.db.get_candidates()
                self.update_box()
                QMessageBox.information(self, " Success", f"Candidate '{name}' removed from {position}!")
        else:
            QMessageBox.warning(self, " Error", "Candidate does not exist.")
