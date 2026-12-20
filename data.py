class OrderData:
    BASE_ORDER_PAYLOAD = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-25",
        "comment": "Saske, come back to Konoha"
    }

    COLORS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ]


class ResponseMessages:
    COURIER_DUPLICATE_LOGIN = "Этот логин уже используется"
    COURIER_NOT_ENOUGH_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    COURIER_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
    COURIER_NOT_FOUND = "Учетная запись не найдена"