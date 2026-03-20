
from main import *

class LoginWindow(QMainWindow) :
    def __init__(self, main_win) :
        QMainWindow.__init__(self)
        from login_page import Ui_MainWindow
        import scrapper
        
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
    
        
        # ==>> REMOVE TITLE BAR
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        
        self.ui.verticalLayout.setContentsMargins(11, 11, 11, 11)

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

        # CLOSE
        self.ui.button_close.clicked.connect(lambda: self.close())
        
        self.ui.signup_page_button.clicked.connect(lambda: self.setSignupPage())
        self.ui.login_page_button.clicked.connect(lambda: [self.setLoginPage(), self.ui.info_label.setText('')])
        
        # signup button
        self.ui.signup_button.clicked.connect(lambda: scrapper.signup(self))
        
        # login button
        self.ui.login_button.clicked.connect(lambda: scrapper.login(self, main_win))
    
    def setSignupPage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.signup_page)
        
    def setLoginPage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.login_page)
