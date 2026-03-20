from main import *
from main_window import MainWindow

class ProductList(MainWindow):
    def update_ui(self):
        self.ui.button_add_product.hide()
        self.ui.scrollArea_2.setWidgetResizable(True)
        self.ui.scrollArea_2.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.content = QFrame()
        policy = QSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.content.setSizePolicy(policy)
        self.ui.scrollArea_2.setWidget(self.content)

        self.main_vbox = QVBoxLayout(self.content)
        self.main_vbox.setSpacing(5)
        self.main_vbox.addStretch(1)  # Ensure rows stick to top
        
        self.main_vbox.setContentsMargins(0, 0, 0, 0)

        self.column_labels = ['ID', 'Name', 'URL', 'Price', 'Last Checked']
        
        # Width control (optional)
        self.min_widths = {
            'ID': 80,
            'Price': 100,
            'Last Checked': 180
        }

        self.stretch_map = {
            'Name': 1,
            'URL': 2  # URL
        }

        # # Add header once
        # ProductList.add_header(self)

        # Add custom rows
        # ProductList.add_download(self, ['1', 'Product A', 'http://example.com/a', '$10', '2025-05-13'])
        # ProductList.add_download(self, ['2', 'Product B', 'http://example.com/b', '$15', '2025-05-12'])
        
    def add_header(self):
        header_frame = QFrame()
        # header_frame.setStyleSheet("background-color: #dcdcdc; border:none;")  # Light gray for header
        header_frame.setStyleSheet("border-bottom: 1px solid rgba(255, 255, 255, 160); border-radius:0px;")  # Light gray for header
        header_frame.setMinimumHeight(50)

        header_layout = QHBoxLayout(header_frame)
        header_layout.setSpacing(10)
        header_layout.setContentsMargins(40, 10, 40, 10)

        for label_name in self.column_labels:
            label = QLabel(f"{label_name}")
            # label.setStyleSheet("border: 1px solid gray; padding: 4px;")
            label.setStyleSheet("color: rgba(255, 255, 255, 180);" 
                                "border:none;"
                                "font-family: 'Roboto Medium';"
                                "font-size: 15px;")

            if label_name in self.min_widths:
                label.setMinimumWidth(self.min_widths[label_name])
                header_layout.addWidget(label)
            else:
                header_layout.addWidget(label, self.stretch_map.get(label_name, 1))


        self.main_vbox.insertWidget(self.main_vbox.count() - 1, header_frame)

    def add_download(self, row_data):
        row_frame = QFrame()
        row_frame.setMinimumHeight(50)
        row_frame.setStyleSheet("border-bottom: 1px solid rgba(255, 255, 255, 160); border-radius:0px;")

        row_layout = QHBoxLayout(row_frame)
        row_layout.setSpacing(10)
        row_layout.setContentsMargins(40, 10, 40, 10)

        for i, text in enumerate(row_data):
            label = QLabel(text)
            label.setStyleSheet("color: rgba(255, 255, 255, 180); border:none;")
            label.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
            # label.setText(label.fontMetrics().elidedText(text, Qt.ElideRight, 300))

            if self.column_labels[i] in self.min_widths:
                label.setMinimumWidth(self.min_widths[self.column_labels[i]])
                row_layout.addWidget(label)
            else:
                row_layout.addWidget(label, self.stretch_map.get(self.column_labels[i], 1))

        self.main_vbox.insertWidget(self.main_vbox.count() - 1, row_frame)