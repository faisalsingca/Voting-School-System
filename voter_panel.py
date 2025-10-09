from PyQt6.QtWidgets import *
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from styles import style


class VoterPanel(QWidget):
    def __init__(self, db):
        super().__init__()
        self.setWindowTitle("Vote Here")
        self.showMaximized()
        self.setStyleSheet(style)
        self.db = db
        self.candidates_by_position = self.db.get_candidates()

        # Main title
        title = QLabel("Cast Your Vote")
        title.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white; padding: 30px;")

        # Subtitle
        subtitle = QLabel("Make your voice heard!")
        subtitle.setFont(QFont("Arial", 16))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #cccccc; padding: 10px; margin-bottom: 20px;")

        # Voter name input
        name_label = QLabel("Your Name:")
        name_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        name_label.setStyleSheet("color: white;")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your full name...")
        self.name_input.setStyleSheet("margin: 10px;")

        # Position labels with better styling
        president_label = QLabel("Vote for President")
        president_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        president_label.setStyleSheet("color: #00c6ff; margin-top: 20px;")

        vice_label = QLabel("Vote for Vice President")
        vice_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        vice_label.setStyleSheet("color: #00c6ff; margin-top: 20px;")

        secretary_label = QLabel("Vote for Secretary")
        secretary_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        secretary_label.setStyleSheet("color: #00c6ff; margin-top: 20px;")

        # Combo boxes
        self.box_president = QComboBox()
        self.box_president.addItems(self.candidates_by_position.get("President", []))
        self.box_president.setStyleSheet("margin: 10px;")

        self.box_vice = QComboBox()
        self.box_vice.addItems(self.candidates_by_position.get("Vice President", []))
        self.box_vice.setStyleSheet("margin: 10px;")

        self.box_secretary = QComboBox()
        self.box_secretary.addItems(self.candidates_by_position.get("Secretary", []))
        self.box_secretary.setStyleSheet("margin: 10px;")

        # Buttons
        vote_btn = QPushButton("Submit Vote")
        vote_btn.setMinimumHeight(50)
        vote_btn.setStyleSheet("""
            QPushButton {
                background-color: #00c6ff;
                font-size: 18px;
                margin: 20px;
            }
            QPushButton:hover {
                background-color: #0072ff;
            }
        """)

        back_btn = QPushButton("Back to Home")
        back_btn.setMinimumHeight(45)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)

        # Connect buttons
        vote_btn.clicked.connect(self.vote)
        back_btn.clicked.connect(self.go_back)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch(1)

        # Form container
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setContentsMargins(50, 20, 50, 20)

        form_layout.addWidget(name_label)
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(president_label)
        form_layout.addWidget(self.box_president)
        form_layout.addWidget(vice_label)
        form_layout.addWidget(self.box_vice)
        form_layout.addWidget(secretary_label)
        form_layout.addWidget(self.box_secretary)

        layout.addWidget(form_widget)
        layout.addStretch(1)
        layout.addWidget(vote_btn)
        layout.addWidget(back_btn)

        self.setLayout(layout)

    def go_back(self):
        from MainWindow import LoginWindow
        self.login = LoginWindow()
        self.login.show()
        self.close()

    def vote(self):
        name = self.name_input.text().strip()
        if not name:
            QMessageBox.warning(self, "Missing Information", "Please enter your name.")
            return

        existing_votes = self.db.get_all_votes()
        if any(voter == name for voter, *_ in existing_votes):#any means tries to compare the name of an existing ones voters
            QMessageBox.warning(self, "Already Voted", "You have already voted!")
            return

        self.db.save_vote(
            name,
            self.box_president.currentText(),
            self.box_vice.currentText(),
            self.box_secretary.currentText()
        )
        QMessageBox.information(self, "Vote Submitted", f"Thank you {name}, your votes have been recorded!")

        from MainWindow import LoginWindow
        self.login = LoginWindow()
        self.login.show()
        self.close()