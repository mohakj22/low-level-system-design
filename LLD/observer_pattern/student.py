from enum import Enum
from typing import Any

from LLD.observer_pattern.observable import Observable
from LLD.observer_pattern.observer import Observer

class Gender(Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHER = "OTHER"

class PositionOfResponsibility(Enum):
    HEAD_BOY = "HEAD_BOY"
    HEAD_GIRL = "HEAD_GIRL"
    SCHOOL_CAPTAIN = "SCHOOL_CAPTAIN"
    SCHOOL_VICE_CAPTAIN = "SCHOOL_VICE_CAPTAIN"
    HOUSE_CAPTAIN = "HOUSE_CAPTAIN"
    HOUSE_VICE_CAPTAIN = "HOUSE_VICE_CAPTAIN"


class Student(Observable):

    def __init__(
        self,
        roll_number: str,
        name: str,
        age: int,
        gender: Gender,
        mobile_number: str,
        email_id: str,
        parent_email_ids: dict[str, str],
        parent_mobile_numbers: dict[str, str],
        standard: str,
        section: str,
        class_teacher: str,
        class_teacher_email: str,
        hobbies: list[str],
        observers: dict[str, Observer],
        exam_records: dict[str, Any],
        position_of_responsibility: PositionOfResponsibility | None = None,
    ):
        super().__init__(observers)
        self.roll_number = roll_number
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile_number = mobile_number
        self.email_id = email_id
        self.parent_email_ids = parent_email_ids
        self.parent_mobile_numbers = parent_mobile_numbers
        self.standard = standard
        self.section = section
        self.class_teacher = class_teacher
        self.class_teacher_email = class_teacher_email
        self.hobbies = hobbies
        self.exam_records = exam_records
        self.position_of_responsibility = position_of_responsibility

    __VALID_KEYS_TO_UPDATE_STUDENT_DATA = [
        "name",
        "age",
        "mobile_number",
        "email_id",
        "parent_email_ids",
        "parent_mobile_numbers",
        "standard",
        "section",
        "class_teacher",
        "class_teacher_email",
        "hobbies",
        "exam_records",
        "position_of_responsibility",
    ]

    def add_observer(self, observer_name_key: str, observer: Observer):
        self._observers[observer_name_key] = observer

    def remove_observer(self, observer_name_key: str):
        del self._observers[observer_name_key]

    def notify_observers(self):
        for observer in self._observers.values():
            observer.update()

    def update_data(self, **kwargs):
        for key in kwargs.keys():
            if key not in self.__VALID_KEYS_TO_UPDATE_STUDENT_DATA:
                raise KeyError(f"{key} is not a valid key")

        for key, value in kwargs.items():
            setattr(self, key, value)

        self.notify_observers()

