UNITS = {
    "длина": {"мм": 0.001, "см": 0.01, "дм": 0.1, "м": 1, "км": 1000},
    "масса": {"мг": 0.000001, "г": 0.001, "кг": 1, "т": 1000},
    "время": {"мс": 0.001, "с": 1, "мин": 60, "ч": 3600, "сут": 86400},
    "сила тока": {"мА": 0.001, "А": 1, "кА": 1000},
    "температура": {}
}

def convert(category, from_unit, to_unit, value):
    if from_unit == to_unit:
        return value
    if category in UNITS and category != "температура":
        factors = UNITS[category]
        if from_unit not in factors or to_unit not in factors:
            raise ValueError("Неизвестная единица измерения")
        base_value = value * factors[from_unit]
        result = base_value / factors[to_unit]
        return result
    elif category == "температура":
        if from_unit == "°C" and to_unit == "K":
            return value + 273.15
        elif from_unit == "K" and to_unit == "°C":
            return value - 273.15
        else:
            raise ValueError("Неподдерживаемая комбинация единиц термодинамической температуры")
    else:
        raise ValueError("Неизвестная категория")