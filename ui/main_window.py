from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QFileDialog,
    QMessageBox,
    QProgressBar,
    QVBoxLayout,
    QHBoxLayout
)

from core.converter import convert_pdf_to_docx
from PySide6.QtCore import QThread
from core.worker import Worker

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("PDF Converter Pro")
        self.resize(700, 400)

        self.setup_ui()

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()

        # ---------------- Title ----------------

        title = QLabel("PDF Converter Pro")
        title.setStyleSheet("""
            font-size:22px;
            font-weight:bold;
            padding:10px;
        """)

        # ---------------- Input ----------------

        input_label = QLabel("Input PDF")

        self.input_path = QLineEdit()
        self.input_path.setPlaceholderText("Choose PDF...")

        browse_pdf = QPushButton("Browse")
        browse_pdf.clicked.connect(self.select_pdf)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.input_path)
        input_layout.addWidget(browse_pdf)

        # ---------------- Output ----------------

        output_label = QLabel("Output DOCX")

        self.output_path = QLineEdit()
        self.output_path.setPlaceholderText("Choose output file...")

        browse_output = QPushButton("Browse")
        browse_output.clicked.connect(self.select_output)

        output_layout = QHBoxLayout()
        output_layout.addWidget(self.output_path)
        output_layout.addWidget(browse_output)

        # ---------------- Status ----------------

        status_title = QLabel("Status")

        self.status_label = QLabel("Ready")

        # ---------------- Progress ----------------

        progress_title = QLabel("Progress")

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)

        # ---------------- Convert Button ----------------

        self.convert_button = QPushButton("Convert")
        self.convert_button.clicked.connect(self.convert_file)

        # ---------------- Layout ----------------

        main_layout.addWidget(title)

        main_layout.addWidget(input_label)
        main_layout.addLayout(input_layout)

        main_layout.addWidget(output_label)
        main_layout.addLayout(output_layout)

        main_layout.addWidget(status_title)
        main_layout.addWidget(self.status_label)

        main_layout.addWidget(progress_title)
        main_layout.addWidget(self.progress_bar)

        main_layout.addWidget(self.convert_button)

        central_widget.setLayout(main_layout)

        # ---------------- Styling ----------------

        self.setStyleSheet("""

            QWidget{
                font-size:11pt;
            }

            QPushButton{
                padding:8px;
                font-size:11pt;
            }

            QLineEdit{
                padding:6px;
            }

            QProgressBar{
                height:22px;
            }

        """)

    # --------------------------------------------------

    def select_pdf(self):

        pdf, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF",
            "",
            "PDF Files (*.pdf)"
        )

        if pdf:
            self.input_path.setText(pdf)

    # --------------------------------------------------

    def select_output(self):

        docx, _ = QFileDialog.getSaveFileName(
            self,
            "Save DOCX",
            "",
            "Word Document (*.docx)"
        )

        if docx:
            self.output_path.setText(docx)

    # --------------------------------------------------

    def convert_file(self):

        pdf = self.input_path.text().strip()
        docx = self.output_path.text().strip()

        if not pdf:

            QMessageBox.warning(
                self,
                "Missing PDF",
                "Please select a PDF file."
            )
            return

        if not docx:

            QMessageBox.warning(
                self,
                "Missing Output",
                "Please choose where to save the DOCX."
            )
            return

        self.progress_bar.setRange(0, 0)
        self.status_label.setText("Converting...")
        self.convert_button.setEnabled(False)
        self.thread = QThread()
        self.worker = Worker(pdf, docx)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.conversion_finished)
        self.worker.error.connect(self.conversion_error)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()
        

    def conversion_finished(self):
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(100)
        self.status_label.setText("Finished")
        self.convert_button.setEnabled(True)
        QMessageBox.information(
            self,
            "Success",
            "Conversion completed successfully!"
    )


    def conversion_error(self, message):
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.status_label.setText("Failed")
        self.convert_button.setEnabled(True)
        QMessageBox.critical(
            self,
            "Error",
            message
        )


