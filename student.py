class Student:


    def __init__(self, name: str, scores: list[int]):
        self.__name = name
        self.__scores = scores

    def get_name(self) -> str:
        return self.__name

    def get_scores(self) -> list[int]:
        return self.__scores

    def get_best_score(self) -> int:
        return max(self.__scores)

    def get_grades(self) -> list[str]:
        grades = []
        best = self.get_best_score()

        for score in self.__scores:

            if score >= best - 10:
                grades.append("A")

            elif score >= best - 20:
                grades.append("B")

            elif score >= best - 30:
                grades.append("C")

            elif score >= best - 40:
                grades.append("D")

            else:
                grades.append("F")

        return grades