import string


class Pet:
    _count = 0
    # _objPet = []
    _f = None
    _l = None

    def __init__(self, name):
        self.name = name
        self.__class__._count += 1
        # self._objPet.append(self)
        if not self.__class__._f:
            self.__class__._f = self
        self.__class__._l = self

    @classmethod
    def first_pet(cls):
        if cls._l:  # cls._objPet:
            return cls._l  # cls._objPet[0]

    @classmethod
    def last_pet(cls):
        if cls._f:  # cls._objPet:
            return cls._f  # cls._objPet[-1]

    @classmethod
    def num_of_pets(cls):
        return cls._count


pet1 = Pet('Ratchet')
pet2 = Pet('Clank')
pet3 = Pet('Rivet')

print(Pet.first_pet().name)
print(Pet.last_pet().name)
print(Pet.num_of_pets(), pet1.first_pet().name)


class StrExtension:
    vwel_letters = ['a', 'e', 'i', 'o', 'u', 'y']
    vwel_letters.extend([i.upper() for i in vwel_letters])
    # def __init__(self, letters):
    #     self.letters = letters

    @staticmethod
    def remove_vowels(letters):
        # print('vwel_letters', StrExtension.vwel_letters)
        return ''.join(i for i in letters if i not in StrExtension.vwel_letters)

    @staticmethod
    def leave_alpha(letters):
        return ''.join(i for i in letters if i in string.ascii_letters)

    @staticmethod
    def replace_all(string, chars, char):
        return ''.join(i if i not in chars else char for i in string)


print()

print(StrExtension.remove_vowels('Python'))
print(StrExtension.remove_vowels('Stepik'))

print(StrExtension.leave_alpha('Python111'))
print(StrExtension.leave_alpha('__Stepik__()'))

print(StrExtension.replace_all('Python', 'Ptn', '-'))
print(StrExtension.replace_all('Stepik', 'stk', '#'))

print()


class CaseHelper:

    @staticmethod
    def is_snake(string):
        if string.islower() and ' ' not in string:
            return True
        return False

    @staticmethod
    def is_upper_camel(string):
        if not string.islower() and string[0].isupper():
            return True
        return False

    @staticmethod
    def to_snake(string):
        string = string[0].lower() + string[1:]
        return ''.join([i if i.islower() else f'_{i}'.lower() for i in string])

    @staticmethod
    def to_upper_camel(string):
        string = string.capitalize()
        return ''.join([i.capitalize() for i in string.split('_')])


# '_' in string and   all(i.islower() for i in string)
print(CaseHelper.is_snake('beegeek'))
print(CaseHelper.is_snake('bee_geek'))
print(CaseHelper.is_snake('Beegeek'))
print(CaseHelper.is_snake('BeeGeek'))
print()


print(CaseHelper.to_snake('Beegeek'), 'Beegeek'.capitalize())
print(CaseHelper.to_snake('BeeGeek'), 'BeeGeek'.capitalize())

print(CaseHelper.to_upper_camel('beegeek'), 'beegeek'.capitalize())
print(CaseHelper.to_upper_camel('bee_geek'), 'bee_geek'.capitalize())
print()

cases = ['assert_equal', 'tear_down', 'assertEqual', 'setUp', 'tearDown',
         'run', 'exit', 'setup', 'AssertEqual', 'SetUp', 'ItsWednesdayMyDudes']

for case in cases:
    print(CaseHelper.is_upper_camel(case))


print()
print([i.islower() for i in ['assertEqual', 'setUp', 'tearDown']])


class ElectricCar:
    def __init__(self, color):
        if not ElectricCar.is_valid(color):
            raise ValueError
        self._color = color

    @staticmethod
    def is_valid(data):
        return isinstance(data, str) and data.isalpha()


car = ElectricCar('black')

print(ElectricCar.is_valid('yellow'))
print(car.is_valid('yellow'))
