class SolarSystem:
    def __init__(self, name: str, age_billion_years: float, number_of_planets: int, central_star: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название солнечной системы должно быть непустой строкой")
        if not isinstance(age_billion_years, (int, float)) or age_billion_years <= 0:
            raise ValueError("Возраст должен быть положительным числом")
        if not isinstance(number_of_planets, int) or number_of_planets <= 0:
            raise ValueError("Количество планет должно быть положительным целым числом")
        if not isinstance(central_star, str) or not central_star.strip():
            raise ValueError("Название центральной звезды должно быть непустой строкой")

        self.name = name
        self.age_billion_years = age_billion_years
        self.number_of_planets = number_of_planets
        self.central_star = central_star
        self.known_planets = []

    def add_planet(self, planet_name: str) -> None:
        """
        Добавляет планету в список известных планет системы.

        :param planet_name: Название планеты

        :raise ValueError: Если планета уже существует

        Примеры:
        >>> system = SolarSystem("Солнечная система", 4.6, 8, "Солнце")
        >>> system.add_planet("Земля")
        >>> system.known_planets
        ['Земля']
        >>> system.add_planet("Земля")
        Traceback (most recent call last):
        ...
        ValueError: Планета Земля уже существует в системе
        """
        if not isinstance(planet_name, str) or not planet_name.strip():
            raise ValueError("Название планеты должно быть непустой строкой")
        if planet_name in self.known_planets:
            raise ValueError(f"Планета {planet_name} уже существует в системе")
        self.known_planets.append(planet_name)

    def calculate_star_life_remaining(self, total_life_billion_years: float) -> float:
        """
        Рассчитывает оставшееся время жизни звезды.

        :param total_life_billion_years: Общая продолжительность жизни звезды в миллиардах лет

        :return: Оставшееся время жизни звезды в миллиардах лет

        :raise ValueError: Если общая жизнь меньше текущего возраста

        Примеры:
        >>> system = SolarSystem("Солнечная система", 4.6, 8, "Солнце")
        >>> system.calculate_star_life_remaining(10.0)
        5.4
        """
        if not isinstance(total_life_billion_years, (int, float)):
            raise TypeError("Общая жизнь звезды должна быть числом")
        if total_life_billion_years <= self.age_billion_years:
            raise ValueError("Общая жизнь звезды должна быть больше текущего возраста")
        return total_life_billion_years - self.age_billion_years

    def is_habitable_zone(self, distance_from_star_au: float) -> bool:
        """
        Проверяет, находится ли планета в обитаемой зоне (условно от 0.95 до 1.37 а.е.).

        :param distance_from_star_au: Расстояние от звезды в астрономических единицах

        :return: True если планета в обитаемой зоне, иначе False

        Примеры:
        >>> system = SolarSystem("Солнечная система", 4.6, 8, "Солнце")
        >>> system.is_habitable_zone(1.0)
        True
        >>> system.is_habitable_zone(2.0)
        False
        """
        if not isinstance(distance_from_star_au, (int, float)):
            raise TypeError("Расстояние должно быть числом")
        if distance_from_star_au <= 0:
            raise ValueError("Расстояние должно быть положительным числом")
        return 0.95 <= distance_from_star_au <= 1.37
    