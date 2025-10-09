from PyQt6.QtWidgets import *
from PyQt6.QtGui import QFont, QPainter, QColor
from PyQt6.QtCore import Qt
from styles import style
from PyQt6.QtCharts import QChart, QChartView, QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis

class ResultsPanel(QWidget):
    def __init__(self, db):
        super().__init__()
        self.setWindowTitle("Voting Results")
        self.showMaximized()
        self.setStyleSheet(style)
        self.db = db

        title = QLabel("Election Results")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white; padding: 20px;")

        self.result_btn = QPushButton("Show Results")
        back_btn = QPushButton("Back to Home")
        self.result_btn.clicked.connect(self.show_results)
        back_btn.clicked.connect(self.go_back)

        # Create a widget to hold the chart
        self.chart_view = QChartView()
        self.chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(self.result_btn)
        layout.addWidget(self.chart_view)
        layout.addWidget(back_btn)
        self.setLayout(layout)

    def go_back(self):
        from MainWindow import LoginWindow
        self.login = LoginWindow()
        self.login.show()
        self.close()

    def show_results(self):
        all_votes = self.db.get_all_votes()
        if not all_votes:
            QMessageBox.information(self, "Results", "No votes have been cast yet.")
            return

        tally = {
            "President": {},
            "Vice President": {},
            "Secretary": {}
        }

        #Tallying the votes
        for voter, president, vice_president, secretary, timestamp in all_votes:
            #CREATING/COUNTING                       CHECKING/READING
            tally["President"][president] = tally["President"].get(president, 0) + 1
            tally["Vice President"][vice_president] = tally["Vice President"].get(vice_president, 0) + 1
            tally["Secretary"][secretary] = tally["Secretary"].get(secretary, 0) + 1

        # Create chart
        chart = QChart()
        chart.setTitle("Election Results")
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        # Create a bar series to hold all bar sets
        series = QBarSeries()

        # Define distinct colors for each position
        colors = [
            QColor(255, 99, 132),  # Red - President
            QColor(54, 162, 235),  # Blue - Vice President
            QColor(255, 206, 86)   # Yellow - Secretary
        ]

        # Create bar sets for each position
        positions = ["President", "Vice President", "Secretary"]
        bar_sets = []

        for i, position in enumerate(positions):
            bar_set = QBarSet(position)
            bar_set.setColor(colors[i])
            bar_sets.append(bar_set)

        # Sort candidates within each position by vote count (highest to lowest)
        sorted_candidates_by_position = {}
        category_labels = []

        for position in positions:
            # Sort candidates by votes (descending)
            sorted_candidates = sorted(tally[position].items(), key=lambda x: x[1], reverse=True)
            sorted_candidates_by_position[position] = sorted_candidates

            # Create category labels in format "Candidate (Position)"
            for candidate, votes in sorted_candidates:
                category_labels.append(f"{candidate}\n({position})")

        # Add data to bar sets,it is grouped by position
        for position_idx, position in enumerate(positions):
            for position_inner in positions:
                if position_inner == position:
                    # Add actual votes for this position
                    for candidate, votes in sorted_candidates_by_position[position_inner]:
                        bar_sets[position_idx].append(votes)
                else:
                    # Add zeros for other positions to maintain alignment
                    for _ in sorted_candidates_by_position[position_inner]:
                      bar_sets[position_idx].append(0)

        # Add bar sets to series
        for bar_set in bar_sets:
            series.append(bar_set)

        # Add series to chart
        chart.addSeries(series)

        # Create X-axis with category labels
        axis_x = QBarCategoryAxis()
        axis_x.append(category_labels)
        axis_x.setLabelsColor(Qt.GlobalColor.white)
        axis_x.setTitleText("Candidates by Position")
        axis_x.setLabelsAngle(-45)  # Rotate labels for better readability
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)

        # Create Y-axis
        axis_y = QValueAxis()
        axis_y.setLabelFormat("%d")
        axis_y.setTitleText("Votes")
        axis_y.setLabelsColor(Qt.GlobalColor.white)
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)

        # Set chart theme
        chart.setTheme(QChart.ChartTheme.ChartThemeDark)
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)

        # Update the chart view
        self.chart_view.setChart(chart)

        # Also show text results in message box for reference
        result_text = ""
        for position in ["President", "Vice President", "Secretary"]:
            result_text += f"\n{position}:\n"
            sorted_candidates = sorted(tally[position].items(), key=lambda x: x[1], reverse=True)
            for candidate, count in sorted_candidates:
                result_text += f"  {candidate}: {count} vote(s)\n"

        QMessageBox.information(self, "Live Results", result_text.strip())