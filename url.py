SITE_URL = 'https://qa-scooter.praktikum-services.ru/' # адресс главной  учебного тренажера Яндекс Самокат

class UrlAndEndpoint:

    SITE_URL = 'https://qa-scooter.praktikum-services.ru/' # адресс главной  учебного тренажера Яндекс Самокат
    #order_page = 'https://qa-scooter.praktikum-services.ru/order' # страница заказа
    #dzen_page = 'https://dzen.ru/?yredirect=true' # адресс главной страницы Дзен
    # POST
    CREATE_COURIER =  f'{SITE_URL}/api/v1/courier'
    LOGIN_COURIER =  f'{SITE_URL}/api/v1/courier/login'
    CREATE_ORDER =  f'{SITE_URL}/api/v1/orders'
    # GET
    ORDER_LIST = f'{SITE_URL}/api/v1/orders'
    GET_ORDER_TRACK = f'{SITE_URL}/api/v1/orders/track'
    # DELETE
    DELETE_COURIER =  f'{SITE_URL}/api/v1/courier/'