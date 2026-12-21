from num2words import num2words

from pytrovich.enums import NamePart, Case
from pytrovich.detector import PetrovichGenderDetector
from pytrovich.maker import PetrovichDeclinationMaker 


detector = PetrovichGenderDetector()
maker = PetrovichDeclinationMaker()


def gen_initials(full_name):
    name_split = full_name.split(' ')
    try:
        return f'{name_split[1][0]}.{name_split[2][0]}. {name_split[0]}'
    except:
        return f'{name_split[1][0]}. {name_split[0]}'

def gen_genetive(full_name):
    middlename = ''
    try:
        lastname, firstname, middlename = full_name.split(' ')
        gender = detector.detect(
            firstname=firstname,
            lastname=lastname,
            middlename=middlename
        )
        gender = detector.detect(
            firstname=firstname,
            lastname=lastname,
            middlename=middlename
        )
    except ValueError:
        lastname, firstname = full_name.split(' ')
        gender = detector.detect(
            firstname=firstname,
            lastname=lastname,
        )
        gender = detector.detect(
            firstname=firstname,
            lastname=lastname,
        )

    genetive_lastname = maker.make(
        original_name=lastname,
        gender=gender,
        case_to_use=Case.GENITIVE,
        name_part=NamePart.LASTNAME
    )
    genetive_firstname = maker.make(
        original_name=firstname,
        gender=gender,
        case_to_use=Case.GENITIVE,
        name_part=NamePart.FIRSTNAME
    )
    genetive_middlename = maker.make(
        original_name=firstname,
        gender=gender,
        case_to_use=Case.GENITIVE,
        name_part=NamePart.MIDDLENAME
    )
    return f'{genetive_lastname} {genetive_firstname} {genetive_middlename}'
    

