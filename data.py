
class Message:
    CREATE_COUNTER = '{"ok":true}'
    CREATE_EXISTING_COUNTER = '{"code":409,"message":"Этот логин уже используется"}'
    CREATE_COUNTER_WITHOUT_LOGIN = '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'
    LOGIN_COURIER = 'id'
    LOGIN_COURIER_WITHOUT_DATA = '{"code":400,"message":"Недостаточно данных для входа"}'
    LOGIN_NOT_EXISTING_COURIER = '{"code":404,"message":"Учетная запись не найдена"}'
    CREATE_ORDER = 'track'
    LIST_OF_ORDERS = 'orders'
    DELETE_COURIER = '{"ok":true}'
    DELETE_COURIER_WHIHOUT_ID = '{"code":400,"message":"Недостаточно данных для удаления курьера"}'
    DELETE_NOT_EXISTING_COURIER = '{"code":404,"message":"Курьера с таким id нет."}'


class Users:
    user_one = {
        'name': 'Пользователь',
        'lastname': 'Тестовый',
        'address': 'Москва',
        'metrostation': 1,
        'phone': '+79999999999',
        'rentTime': 1,
        'deliveryDate': '2025-12-30',
        'comment': 'Тестовый прогон',
        'color': []
    }

