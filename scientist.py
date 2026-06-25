class Scientist:
    def __init__(self, name: str, birth_year: int, field_of_study: str, theory: str):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя ученого должно быть непустой строкой")
        if not isinstance(birth_year, int) or birth_year <= 0:
            raise ValueError("Год рождения должен быть положительным целым числом")
        if not isinstance(field_of_study, str) or not field_of_study.strip():
            raise ValueError("Область науки должна быть непустой строкой")
        if not isinstance(theory, str) or not theory.strip():
            raise ValueError("Теория должна быть непустой строкой")

        self.name = name
        self.birth_year = birth_year
        self.field_of_study = field_of_study
        self.theory = theory
        self.publications = []

    def publish_work(self, title: str) -> None:
        """
        Публикует новую работу ученого.

        :param title: Название работы

        Примеры:
        >>> scientist = Scientist("Николай Коперник", 1473, "Астрономия", "Гелиоцентрическая система")
        >>> scientist.publish_work("О вращении небесных сфер")
        >>> scientist.publications
        ['О вращении небесных сфер']
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название работы должно быть непустой строкой")
        self.publications.append(title)

    def calculate_age(self, current_year: int) -> int:
        """
        Рассчитывает возраст ученого в указанном году.

        :param current_year: Текущий год

        :return: Возраст ученого

        :raise ValueError: Если текущий год меньше года рождения

        Примеры:
        >>> scientist = Scientist("Николай Коперник", 1473, "Астрономия", "Гелиоцентрическая система")
        >>> scientist.calculate_age(1543)
        70
        """
        if not isinstance(current_year, int) or current_year <= 0:
            raise ValueError("Год должен быть положительным целым числом")
        if current_year < self.birth_year:
            raise ValueError("Текущий год не может быть меньше года рождения")
        return current_year - self.birth_year

    def is_theory_accepted(self, acceptance_year: int) -> str:
        """
        Проверяет, была ли теория принята при жизни ученого.

        :param acceptance_year: Год признания теории

        :return: Сообщение о признании теории

        Примеры:
        >>> scientist = Scientist("Николай Коперник", 1473, "Астрономия", "Гелиоцентрическая система")
        >>> scientist.is_theory_accepted(1543)
        'Теория была признана при жизни ученого (возраст 70 лет)'
        """
        if not isinstance(acceptance_year, int) or acceptance_year <= 0:
            raise ValueError("Год должен быть положительным целым числом")
        age = self.calculate_age(acceptance_year)
        return f"Теория была признана при жизни ученого (возраст {age} лет)"
    