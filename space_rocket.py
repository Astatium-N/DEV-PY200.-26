class SpaceRocket:
    def __init__(self, name: str, fuel_capacity: float, max_speed_kmh: float, payload_capacity_kg: float):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название ракеты должно быть непустой строкой")
        if not isinstance(fuel_capacity, (int, float)) or fuel_capacity <= 0:
            raise ValueError("Емкость топлива должна быть положительным числом")
        if not isinstance(max_speed_kmh, (int, float)) or max_speed_kmh <= 0:
            raise ValueError("Максимальная скорость должна быть положительным числом")
        if not isinstance(payload_capacity_kg, (int, float)) or payload_capacity_kg <= 0:
            raise ValueError("Грузоподъемность должна быть положительным числом")

        self.name = name
        self.fuel_capacity = fuel_capacity
        self.max_speed_kmh = max_speed_kmh
        self.payload_capacity_kg = payload_capacity_kg
        self.current_fuel = fuel_capacity
        self.is_launched = False
        self.current_speed = 0.0

    def launch(self) -> None:
        """
        Запускает ракету.

        :raise ValueError: Если ракета уже запущена или нет топлива

        Примеры:
        >>> rocket = SpaceRocket("Сатурн-5", 1000, 28000, 140000)
        >>> rocket.launch()
        >>> rocket.is_launched
        True
        >>> rocket.launch()
        Traceback (most recent call last):
        ...
        ValueError: Ракета уже запущена
        """
        if self.is_launched:
            raise ValueError("Ракета уже запущена")
        if self.current_fuel <= 0:
            raise ValueError("Нет топлива для запуска")
        self.is_launched = True

    def accelerate(self, target_speed_kmh: float) -> float:
        """
        Ускоряет ракету до целевой скорости.

        :param target_speed_kmh: Целевая скорость в км/ч

        :return: Количество израсходованного топлива

        :raise ValueError: Если скорость превышает максимальную или недостаточно топлива

        Примеры:
        >>> rocket = SpaceRocket("Сатурн-5", 1000, 28000, 140000)
        >>> rocket.launch()
        >>> rocket.accelerate(10000)
        357.14
        >>> rocket.current_speed
        10000
        """
        if not isinstance(target_speed_kmh, (int, float)) or target_speed_kmh <= 0:
            raise ValueError("Целевая скорость должна быть положительным числом")
        if target_speed_kmh > self.max_speed_kmh:
            raise ValueError("Целевая скорость превышает максимальную")
        if not self.is_launched:
            raise ValueError("Ракета не запущена")

        fuel_needed = (target_speed_kmh / self.max_speed_kmh) * self.fuel_capacity

        if fuel_needed > self.current_fuel:
            raise ValueError("Недостаточно топлива для достижения целевой скорости")

        self.current_fuel -= fuel_needed
        self.current_speed = target_speed_kmh
        return round(fuel_needed, 2)

    def land(self) -> None:
        """
        Посадка ракеты.

        Примеры:
        >>> rocket = SpaceRocket("Сатурн-5", 1000, 28000, 140000)
        >>> rocket.launch()
        >>> rocket.land()
        >>> rocket.is_launched
        False
        >>> rocket.current_speed
        0.0
        """
        if not self.is_launched:
            raise ValueError("Ракета уже на земле")
        self.is_launched = False
        self.current_speed = 0.0
