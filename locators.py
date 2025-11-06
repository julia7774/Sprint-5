from selenium.webdriver.common.by import By

# Главная страница
LOGIN_MAIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка "Войти в аккаунт"
ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")  # Кнопка "Личный Кабинет"
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # Кнопка "Конструктор"
LOGO_BUTTON = (By.XPATH, "//div[@class='AppHeader_header__logo__2D0X2']/a")  # Кнопка "Лого"

SECTION_BUNS = (By.XPATH, "//*[span[text()='Булки']]")  # Раздел "Булки"
SECTION_SAUCES = (By.XPATH, "//span[text()='Соусы']")  # Раздел "Соусы"
SECTION_FILLINGS = (By.XPATH, "//span[text()='Начинки']")  # Раздел "Начинки"
SECTION_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")  # Активный раздел

# Форма регистрации
REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")   # Кнопка "Зарегистрироваться"
REGISTRATION_NAME_FIELD = (By.XPATH, "//label[text()='Имя']/following-sibling::input")    # Поле ввода имени
REGISTRATION_EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")   # Поле ввода email
REGISTRATION_PASSWORD_FIELD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле ввода пароля
REGISTRATION_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")   # Ошибка регистрации (пароль)
REGISTRATION_LOGIN_LINK = (By.LINK_TEXT, "Войти")   # Кнопка "Войти"

# Форма авторизации
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")   # Кнопка "Войти"
LOGIN_EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")   # Поле ввода email
LOGIN_PASSWORD_FIELD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле ввода пароля

# Форма восстановления пароля
RECOVERY_LOGIN_LINK = (By.LINK_TEXT, "Войти")   # Кнопка "Войти"

# Профиль
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")   # Кнопка "Выход"
