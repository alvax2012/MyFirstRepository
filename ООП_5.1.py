class MyClass:
    def __new__(cls, *args, **kwargs):
        print(args, kwargs)
        instance = object.__new__(cls)
        return instance


obj = MyClass(1, 2, 3, c=3, d=4)


def f1(a, /, b, *, c=9):
    print(a, b, c)


f1(1, b=2, c=3)

print(f1.__defaults__)
print(f1.__kwdefaults__)


class Cat:
    def __new__(cls, *args, **kwargs):
        print('1. Создание экземпляра класса Cat', args, kwargs)
        instance = object.__new__(cls)
        return instance

    def __init__(self, name):
        print('2. Инициализация созданного экземпляра класса Cat')
        self.name = name


cat = Cat('Кемаль')

print(type(cat))
print(cat.name)

print()


class Config:
    def __new__(cls):
        return Class.

    def __init__(self, program_name, ):
        self.program_name = program_name
        self.environment = environment
        self.loglevel = loglevel
        self.version = version


config = Config()

print(config.program_name)
print(config.environment)
print(config.loglevel)
print(config.version)
