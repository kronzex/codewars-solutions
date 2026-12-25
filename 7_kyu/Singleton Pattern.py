# URL: https://www.codewars.com/kata/534fcca5edb124cfe6000f60/train/python

class Singleton:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

