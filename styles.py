style = """
            QWidget {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0f2027, stop:0.5 #203a43, stop:1 #2c5364);
                color: white;
                font-family: 'Arial';
            }
            QPushButton {
                background-color: #00c6ff;
                border: none;
                border-radius: 10px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
                color: white;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #0072ff;
            }
            QLineEdit, QComboBox {
                padding: 10px;
                border-radius: 8px;
                background-color: white;
                color: #333;
                font-size: 14px;
                margin: 5px;
            }
            QTabWidget::pane {
                border: 2px solid #00c6ff;
                border-radius: 10px;
                margin: 10px;
            }
            QTabBar::tab {
                background: #00c6ff;
                border-radius: 8px;
                padding: 12px 20px;
                margin: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QTabBar::tab:selected {
                background: #0072ff;
                color: white;
            }
            QListWidget {
                background-color: white;
                color: #333;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
            }
        """