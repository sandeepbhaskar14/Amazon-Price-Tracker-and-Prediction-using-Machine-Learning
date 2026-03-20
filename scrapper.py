from main import *
from product_list import ProductList

# importing login window
from login_window import LoginWindow

# importing message window
from show_message import messageWindow

from product_list import ProductList

# globals
product_name = ''
url = ''
product_price = None

LOGGED_IN = False

# worker thread to acheive parallelism and avoid GUI frezzing
class WorkerThread(QThread): 
    # esatablishes a connection between secondary thread and main thread
    data_fetched = pyqtSignal(dict)      # for JSON or general metadata
    products_data_fetched = pyqtSignal(str)      # for JSON or general metadata
    image_fetched = pyqtSignal(bytes)    # specifically for image data 
    
    def __init__(self, data, method, route, headers=None):
        super().__init__()
        self.data = data
        self.method = method
        self.route = route
        self.headers = headers

    def run(self):
        if self.method == 'POST' and self.route == 'search-product':
            try:
                response = requests.post('http://localhost:5000/search-product', json=self.data)
                self.data_fetched.emit(response.json())
                print("Server responded with:", response.json())
            except requests.exceptions.ConnectionError:
                print(colored('Failed to establish a new connection: [WinError 10061]', 'red'))
                
        elif self.method == 'POST' and self.route == 'add-product':
            try:
                response = requests.post('http://localhost:5000/add-product', json=self.data, headers=self.headers)
                self.data_fetched.emit(response.json())
                print("Server responded with:", response.json())
            except requests.exceptions.ConnectionError:
                print(colored('Failed to establish a new connection: [WinError 10061]', 'red'))
         
        elif self.method == 'POST' and self.route == 'register':
            try:
                response = requests.post('http://localhost:5000/register', json=self.data)
                self.data_fetched.emit(response.json())
                print("Server responded with:", response.json())
            except requests.exceptions.ConnectionError:
                print(colored('Failed to establish a new connection: [WinError 10061]', 'red'))
         
        elif self.method == 'POST' and self.route == 'login':
            try:
                response = requests.post('http://localhost:5000/login', json=self.data)
                self.data_fetched.emit(response.json())
                print("Server responded with:", response.json())
            except requests.exceptions.ConnectionError:
                print(colored('Failed to establish a new connection: [WinError 10061]', 'red'))
         
        elif self.method == 'GET' and self.route == 'static/product_image.jpg':
            
            response = requests.get('http://localhost:5000/{}'.format(self.route), timeout=10)
            response.raise_for_status()
            self.image_fetched.emit(response.content)
         
        elif self.method == 'GET' and self.route == 'get-products':
            
            response = requests.get('http://localhost:5000/{}'.format(self.route), headers=self.headers)
            response.raise_for_status()
            self.products_data_fetched.emit(response.text)
                
                
        
def signup_update_ui(self):
    self.ui.signup_button.setEnabled(True)
    self.ui.label.setText('SIGN UP')
    self.ui.label.setStyleSheet('color:rgba(255, 255, 255, 180);')
    
@pyqtSlot(dict)
def handle_signup_response(self, response):
    if response['status_code'] == 200:   # user registered
        self.ui.uid_lineEdit.setText('')
        self.ui.pass_lineEdit.setText('')
        
        self.ui.info_label.setStyleSheet('color: rgb(0, 255, 127);')
        self.ui.info_label.setText('User registered, go to the login page!')
        
    elif response['status_code'] == 400:  # username already exists
        uid = self.ui.uid_lineEdit.text()
        self.ui.pass_lineEdit.setText('')
        self.ui.uid_lineEdit.setText('')
        
        self.ui.info_label.setStyleSheet('color: rgb(255, 0, 0);')
        self.ui.info_label.setText("User already exists with username '{}'".format(uid))
    
    
def login_update_ui(self):
    self.ui.login_button.setEnabled(True)
    self.ui.label_3.setText('LOG IN')
    self.ui.label_3.setStyleSheet('color:rgba(255, 255, 255, 180);')    

@pyqtSlot(dict)
def handle_login_response(self, response, main_win):
    global LOGGED_IN
    if 'token' in response:   # user logged in
        uname = self.ui.uid_lineEdit_2.text()
        self.ui.uid_lineEdit_2.setText('')
        self.ui.pass_lineEdit_2.setText('')
        self.close()
        
        file = open('auth_token.txt', 'w', encoding='utf-8')
        file.write(response['token'])
        file.close()
        
        LOGGED_IN = True
        
        # update main ui
        main_win.ui.login_button_topbar.setStyleSheet('color:rgb(255, 0, 0)')
        main_win.ui.login_button_topbar.setText('Log Out')
        main_win.ui.login_button_topbar.setStyleSheet('''
                                                    QPushButton{
                                                        color: rgb(255, 0, 0);
                                                        background-color: rgb(38, 42, 52);
                                                        background:none;
                                                        border:none;
                                                        border-radius:5px;
                                                    }
                                                    QPushButton:hover{
                                                        background-color:rgb(56, 63, 77);
                                                    }
                                                      ''')
        
        main_win.ui.loggedin_acc_label.setText('Logged in as: @{}'.format(uname))
        main_win.ui.userName.setText('@{}'.format(uname))
        main_win.ui.user_2.setText('@{}'.format(uname))
        
        
    else:  # username doesn't exists
        # uid = self.ui.uid_lineEdit.text()
        self.ui.pass_lineEdit.setText('')
        self.ui.uid_lineEdit.setText('')
        
        self.ui.info_label2.setStyleSheet('color: rgb(255, 0, 0);')
        self.ui.info_label2.setText("Invalid credentials")
        
# signup function
def signup(self):
    username = self.ui.uid_lineEdit.text()
    password = self.ui.pass_lineEdit.text()
    pattern = r'(?=.*[a-z])(?=.*[A-Z])(?=.*\W)'
    
    self.ui.info_label.setStyleSheet('color:rgb(255, 0, 0);')
    if username == '' or password == '':
        self.ui.info_label.setText("username or password can't be empty")
        
    elif len(password) < 2:
        self.ui.info_label.setText("password must contain at least 2 characters")
        
    elif bool(re.search(pattern, password)) == False:
        self.ui.info_label.setText("password must contain at least 1 upper case, lower case and a special symbol")
        
    else:
        payload = {
            "username":username,
            "password":password
        }
        
        self.ui.signup_button.setEnabled(False)
        self.ui.label.setText('Signing up...')
        self.ui.label.setStyleSheet('color: rgb(0, 255, 127);')
        
        self.thread = WorkerThread(payload, 'POST', 'register')
        self.thread.data_fetched.connect(lambda response: handle_signup_response(self, response))
        self.thread.finished.connect(lambda: signup_update_ui(self))
        self.thread.start()
    
def login(self, main_win):
    self.ui.info_label.setText('')
    
    username = self.ui.uid_lineEdit_2.text()
    password = self.ui.pass_lineEdit_2.text()
    
    if username == '' or password == '':
        self.ui.info_label2.setStyleSheet('color:rgb(255, 0, 0);')
        self.ui.info_label2.setText("username or password can't be empty")
    else:
        payload = {
            "username":username,
            "password":password
        }

        self.ui.login_button.setEnabled(False)
        self.ui.label_3.setText('Signing in...')
        self.ui.label_3.setStyleSheet('color: rgb(0, 255, 127);')
        
        self.thread = WorkerThread(payload, 'POST', 'login')
        self.thread.data_fetched.connect(lambda response: handle_login_response(self, response, main_win))
        self.thread.finished.connect(lambda: login_update_ui(self))
        self.thread.start()
        
def process_image(self, response): # set fetched image into UI
    file = open('images/product_image.jpg', 'wb')
    file.write(response)
    file.close()
    
    try:
        # Load an image and set it to the label
        pixmap = QPixmap('images/product_image.jpg') 
        self.ui.product_image.setPixmap(pixmap)

        # Optional: scale the image to fit the label
        self.ui.product_image.setScaledContents(True)
    except:
        self.ui.product_image.setStyleSheet('color:rgb(180, 180, 180)')
        self.ui.product_image.setText("Image couldn't load")
 #       
def fetch_image(self):
    # self.ui.search_label.setText('Searching for product...')
    self.thread2 = WorkerThread(None, 'GET', 'static/product_image.jpg')
    self.thread2.image_fetched.connect(lambda response: process_image(self, response))
    # self.thread.finished.connect(lambda: [self.ui.button_search.setEnabled(True), self.ui.search_label.setText('')])
    self.thread2.start()
        
def search_product_info(self, response):
    global product_name, url, product_price
    
    if response['status_code'] == 200:
        product_name = response['title']
        product_price = response['current_price']
        url = response['url']
        specs = response['specifications']
        
        self.ui.product_label.setText('Product:\n' + product_name)
        self.ui.product_price.setText('Price: ' + product_price)
        self.ui.label_specs.setText('Specificatiions')
        
        for key, value in specs.items():
            self.ui.textEdit.append(key + ' : ' + value)
         
    else: # encountered error
        self.ui.search_label.setText(response['message'])
            
        

def search_product(self):
    url = self.ui.lineEdit.text()
    file = open('search_url.txt', 'w')
    file.write(url + '\n')
    file.close()
    data = {"url":url}
    
    self.ui.button_search.setEnabled(False)
    self.ui.search_label.setText('Searching for product...')
    self.thread = WorkerThread(data, 'POST', 'search-product')
    self.thread.data_fetched.connect(lambda response: search_product_info(self, response))
    self.thread.finished.connect(lambda: [self.ui.button_search.setEnabled(True), 
                                          self.ui.search_label.setText(''),
                                          self.ui.button_add_product.show()])
    self.thread.start()
    
    fetch_image(self)
    
def add_product_update_ui(self, response):
    print(response)
    if response['status_code'] == 401 or response['status_code'] == 403:
        self.ui.search_label.setStyleSheet('color:rgb(255, 0, 0)')
        self.ui.search_label.setText("Can't add product " + response['message'])
        self.error = messageWindow()
        self.error.showError(response)
        self.error.show()
    else:
        self.ui.search_label.setStyleSheet('color:rgb(0, 255, 0)')
        self.ui.search_label.setText(response['message'])
 
def add_product(self):
    global LOGGED_IN, product_name, product_price
        
    if not LOGGED_IN:
        self.window = LoginWindow(self)
        self.window.show()
    else:
        file = open('auth_token.txt', 'r', encoding='utf-8')
        token = file.read()
        file.close()
        
        file = open('search_url.txt', 'r')
        url = file.readlines()[-1].strip('\n')
        file.close()
        
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        payload = {
            "product_name": product_name,
            "url": url,
            "current_price": product_price
        }
            
        self.ui.button_add_product.setEnabled(False)
        self.ui.search_label.setStyleSheet("color: rgb(0, 170, 0); margin-right:10px;")
        self.ui.search_label.setText('Adding product...')
        self.thread = WorkerThread(payload, 'POST', 'add-product', headers=headers)
        self.thread.data_fetched.connect(lambda response: add_product_update_ui(self, response))
        # self.thread.data_fetched.connect(lambda: self.ui.search_label.setText('Product added'))
        self.thread.finished.connect(lambda: self.ui.button_add_product.setEnabled(True))
        self.thread.start()
        
def login_page(self):
    from confirmation_window import ConfirmWindow
    if self.ui.login_button_topbar.text() == 'Log In':
        self.window = LoginWindow(self)
        self.window.show()
    else:
        self.win = ConfirmWindow(self)
        self.win.show()
        
def logout(self, mainwin):
    pass
        
def update_productliist_ui(self, response):
    ProductList.update_ui(self)
    
    response = eval(response)
    if type(response) == dict and response["status_code"] != 200:
        self.error = messageWindow()
        self.error.showError(response)
        self.error.show()
    else:
        ProductList.add_header(self)
        
        no_of_products = len(response)
        for product in response:
            data = [str(product['id']), product['product_name'], product['url'], product['product_price'], product['last_checked']]
            ProductList.add_download(self, data)
        # ProductList.add_download(self, ['1', 'Product A', 'http://example.com/a', '$10', '2025-05-13'])
        
    
def fetch_product_list(self):
    global LOGGED_IN

    if not LOGGED_IN:
        self.window = LoginWindow(self)
        self.window.show()
    else:
        file = open('auth_token.txt', 'r', encoding='utf-8')
        token = file.read()
        file.close()
        
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        self.ui.button_refresh.setEnabled(False)
        self.ui.fetch_product_list_label.setText('Fetching product list..')
        self.thread = WorkerThread(None, 'GET', 'get-products', headers=headers)
        self.thread.products_data_fetched.connect(lambda response: update_productliist_ui(self, response))
        self.thread.finished.connect(lambda: [self.ui.button_refresh.setEnabled(True), self.ui.fetch_product_list_label.setText('')])
        self.thread.start()