## IMPORTING UI MAIN FILE
from main import *
from main_window import MainWindow

## ==>> GLOBALS
GLOBAL_STATE = 0


class UIFunctions(MainWindow) :
    # ==>> Maximize Restore Function
    def maximize_restore(self) :
        global GLOBAL_STATE
        status = GLOBAL_STATE

        # IF NOT MAXIMIZED
        if status == 0 :
            #self.showNormal()
            self.ui.verticalLayout.setContentsMargins(0, 0, 0, 0)
            self.ui.verticalLayout.setSpacing(0)
            self.showMaximized()
            
            # self.ui.frame_43.setMinimumSize(QtCore.QSize(540, 0))

            # SET GLOBAL TO 1
            GLOBAL_STATE = 1

            # SET ICON TO RESTORE
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("Media/restore-down.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            self.ui.button_restore.setIcon(icon)
            self.ui.button_restore.setToolTip("Restore")

        else :
            GLOBAL_STATE = 0
            self.ui.verticalLayout.setContentsMargins(11, 11, 11, 11)
            self.showNormal()
            self.resize(self.width() +1, self.height()+1 )

            # SET ICON TO RESTORE
            icon = QtGui.QIcon()
            icon.addPixmap(QtGui.QPixmap("Media/maximize.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            self.ui.button_restore.setIcon(icon)
            self.ui.button_restore.setToolTip("Maximize")
    
    
    def returnStatus(self) :
        return GLOBAL_STATE


    # ==>>TOGGLE BUTTON
    def toggle(self, maxWidth, enable) :
        if enable :

            # GET WIDTH
            width = self.ui.toggle_frame_left.width()
            maxExtend = maxWidth
            standard = 80

            # SET MAX WIDTH
            if width == 80 :
                widthExtended = maxExtend
            else :
                widthExtended = standard

            # ANIMATION
            self.animation = QPropertyAnimation(self.ui.toggle_frame_left, b"minimumWidth")
            self.animation.setDuration(160)
            self.animation.setStartValue(width)
            self.animation.setEndValue(widthExtended)
            #self.animation.setStartValue(QRect(-200, 0, 200, 600))
            #self.animation.setEndValue(QRect(0, 0, 200, 600))
            self.animation.start()


    
    # UI FUNCTIONS
    def uiDefinitions(self) :

        # ==>> REMOVE TITLE BAR
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        
        self.ui.verticalLayout.setContentsMargins(11, 11, 11, 11)

        ## drop shaodow effect
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(40)
        self.shadow.setXOffset(0)
        self.shadow.setYOffset(0)
        self.shadow.setColor(QtGui.QColor(0, 0, 0, 240))
        self.ui.drop_shadow_frame.setGraphicsEffect(self.shadow)

        # MINIMIZE 
        self.ui.button_minimize.clicked.connect(lambda: self.showMinimized())

        # MAXIMIZE/RESTORE
        self.ui.button_restore.clicked.connect(lambda: UIFunctions.maximize_restore(self))

        # CLOSE
        self.ui.button_close.clicked.connect(lambda: UIFunctions.close_win(self))
        
    def highlightOnClick(self, event):
        default_stylesheet = '''
                                QPushButton{
                                    color:rgba(255, 255, 255, 180);
                                    border-radius:2px;
                                }
                                QPushButton:hover{
                                    background-color:rgb(49, 54, 67);
                                }'''
        onClick_stylesheet = '''QPushButton{
                                    color:rgba(255, 255, 255, 180);
                                    border:none;
                                    border-radius:0px;
                                    background-color:rgb(49, 54, 67);}'''
                                    
        sideframe_df_ssheet = ''
        sideframe_clicked_ssheet = 'QFrame{background-color: rgb(89, 182, 232);}'
        
        buttons = [self.ui.buttonGeneral, self.ui.buttonDefaults, self.ui.buttonAbout, self.ui.button_account]
        sideframes = [self.ui.sideframe5, self.ui.sideframe6, self.ui.sideframe7, self.ui.sideframe8]
        
        for frame in sideframes:
            frame.setStyleSheet(sideframe_df_ssheet)
        
        for button in buttons:
            if button == event:
                button.setStyleSheet(onClick_stylesheet)
                sideframes[buttons.index(button)].setStyleSheet(sideframe_clicked_ssheet)
            else:
                button.setStyleSheet(default_stylesheet)
                
    def highlightSideFrame(self, frame):
        default_stylesheet = ''
        onClick_stylesheet = 'QFrame{background-color: rgb(89, 182, 232);}'
        
        sideframes = [self.ui.sideframe1, self.ui.sideframe2, self.ui.sideframe3, self.ui.sideframe4]
        
        for sideframe in sideframes:
            if sideframe == frame:
                sideframe.setStyleSheet(onClick_stylesheet)
            else:
                sideframe.setStyleSheet(default_stylesheet)
     
    def productSearchPage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.home_page)
        UIFunctions.highlightSideFrame(self, self.ui.sideframe1)
     
    def productsListPage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_products)
        UIFunctions.highlightSideFrame(self, self.ui.sideframe2)
     
    def trackPricePage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_track_price)
        UIFunctions.highlightSideFrame(self, self.ui.sideframe3)
     
    # settings page           
    def setGeneralPage(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.generalSettings)
        UIFunctions.highlightOnClick(self, self.ui.buttonGeneral)
        
    def setDefaultPage(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.defaultPage)
        UIFunctions.highlightOnClick(self, self.ui.buttonDefaults)
        
    def setAboutPage(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.aboutPage)
        UIFunctions.highlightOnClick(self, self.ui.buttonAbout)
        
    def setAccountPage(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.account_page)
        UIFunctions.highlightOnClick(self, self.ui.button_account)
        
    def setSettingsPage(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.pageSettings)
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.account_page)
        UIFunctions.highlightOnClick(self, self.ui.button_account)
        UIFunctions.highlightSideFrame(self, self.ui.sideframe4)
        
                 
    def close_win(self) :
        print(colored('Exiting ...', 'red'))
        self.close()
  

   

   
   
