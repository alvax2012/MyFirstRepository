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
    _instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:                       # при первом вызове создаем объект
            cls._instance = object.__new__(cls)
        return cls._instance

    def __init__(self):
        if not self.__class__._initialized:
            self.program_name = 'program_name'
            self.environment = 'environment'
            self.loglevel = 'loglevel'
            self.version = 'version'
            self.__class__._initialized = True


config = Config()
print(config.version)
config1 = Config()
print(config.program_name)
print(config.environment)
print(config.loglevel)
# print(config.version)
print(config1.version)

print(config)
print(str(config))
print(repr(config))
