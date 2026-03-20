
from main import *

class ConfirmWindow(QMainWindow) :
    def __init__(self, main_win) :
        QMainWindow.__init__(self)
        from confirmation_popup import Ui_MainWindow
        import scrapper
        
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
    
        
        # ==>> REMOVE TITLE BAR
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        
        self.ui.horizontalLayout.setContentsMargins(11, 11, 11, 11)

        ## drop shaodow effect
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(15)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(0)
        self.shadow.setColor(QtGui.QColor(0, 0, 0, 255))
        self.ui.drop_shadow_frame.setGraphicsEffect(self.shadow)
        
        # stay always abobe the main window
        # self.setWindowFlags(self.windowFlags() | Qt.WindowStaysOnTopHint)
        self.setWindowFlags(Qt.Tool | Qt.FramelessWindowHint)
        
        # sign out
        self.ui.btn_yes.clicked.connect(lambda: scrapper.logout(self, main_win))
        
        # close window
        self.ui.btn_no.clicked.connect(lambda: self.close())
