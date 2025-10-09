from PyQt6.QtWidgets import *
from PyQt6.QtGui import QFont, QPixmap
from PyQt6.QtCore import Qt
from database import DatabaseManager
from styles import style

ADMIN_PASSWORD = "asd123"
ADMIN_USERNAME = "asd"


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("School Voting System")
        self.resize(800, 500)

        # Create background label
        self.background_label = QLabel(self)
        pixmap = QPixmap("fiasaaaaaaaaaaaaaaaaaal_um_logo.png")
        if not pixmap.isNull():
            pixmap = pixmap.scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                   Qt.TransformationMode.SmoothTransformation)
            self.background_label.setPixmap(pixmap)
        else:
            # Fallback if PNG is not found - create a solid color background
            self.background_label.setStyleSheet("background-color: #2c3e50;")
        self.background_label.setScaledContents(True)
        self.background_label.resize(self.size())

        # Create overlay widget for content
        self.overlay = QWidget(self)
        self.overlay.setGeometry(0, 0, self.width(), self.height())
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 0.2);")  # Semi-transparent overlay

        # Call function get candidates from database
        self.db = DatabaseManager()

        # LABEL AND BTN
        title = QLabel("Welcome to School \nVoting System")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: white; 
            background-color: rgba(74, 144, 226, 0.9); 
            padding: 15px; 
            border-radius: 10px;
            border: 2px solid #ffffff;
        """)

        admin_btn = QPushButton("Admin")
        admin_btn.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        voter_btn = QPushButton("Vote")
        voter_btn.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        results_btn = QPushButton("View Results")
        results_btn.setFont(QFont("Arial", 14, QFont.Weight.Bold))

        # Blue-themed button styling
        button_style = """
            QPushButton {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4a90e2, stop:1 #1e5bb8);
                color: white;
                border: 2px solid #ffffff;
                border-radius: 12px;
                padding: 15px;
                margin: 5px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #5ca0f0, stop:1 #2a6bc8);
                border: 2px solid #e6f0ff;
            }
            QPushButton:pressed {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1e5bb8, stop:1 #4a90e2);
                padding: 16px 14px 14px 16px;
            }
        """
        admin_btn.setStyleSheet(button_style)
        voter_btn.setStyleSheet(button_style)
        results_btn.setStyleSheet(button_style)

        # Make buttons stretch and bigger
        admin_btn.setMinimumHeight(65)
        voter_btn.setMinimumHeight(65)
        results_btn.setMinimumHeight(65)

        # Set size policy to make buttons expand
        button_size_policy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        admin_btn.setSizePolicy(button_size_policy)
        voter_btn.setSizePolicy(button_size_policy)
        results_btn.setSizePolicy(button_size_policy)

        # Calling function
        admin_btn.clicked.connect(self.open_admin_login)
        voter_btn.clicked.connect(self.open_voter)
        results_btn.clicked.connect(self.open_results)

        # Create button container with vertical layout
        button_container = QWidget()
        button_layout = QVBoxLayout(button_container)
        button_layout.setSpacing(15)
        button_layout.setContentsMargins(50, 20, 50, 20)  # Left, Top, Right, Bottom margins

        button_layout.addWidget(admin_btn)
        button_layout.addWidget(voter_btn)
        button_layout.addWidget(results_btn)

        # Main layout - on overlay
        layout = QVBoxLayout(self.overlay)
        layout.addStretch(2)
        layout.addWidget(title)
        layout.addSpacing(30)
        layout.addWidget(button_container)
        layout.addStretch(3)

    def resizeEvent(self, event):
        # Update overlay and background size when window is resized/fullscreen
        if hasattr(self, "overlay") and self.overlay:
            self.overlay.setGeometry(0, 0, self.width(), self.height())
        if hasattr(self, "background_label") and self.background_label:
            self.background_label.resize(self.size())
        return super().resizeEvent(event)

    def open_admin_login(self):
        from admin_panel import AdminPanel
        username, ok1 = QInputDialog.getText(self, "Admin Login", "Enter Username:")
        if ok1:
            password, ok2 = QInputDialog.getText(self, "Admin Login", "Enter admin password:",
                                                 QLineEdit.EchoMode.Password)
            if ok1 and ok2 and password == ADMIN_PASSWORD and username == ADMIN_USERNAME:
                self.admin = AdminPanel(self.db)
                self.admin.show()
                self.close()
            elif ok1:
                QMessageBox.critical(self, "Access Denied", "Incorrect password!")

    def open_voter(self):
        from voter_panel import VoterPanel
        self.voter = VoterPanel(self.db)
        self.voter.show()
        self.close()

    def open_results(self):
        from results_panel import ResultsPanel
        self.results = ResultsPanel(self.db)
        self.results.show()
        self.close()
