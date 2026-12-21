import os
from pprint import pprint
from dotenv import load_dotenv
from dadata import Dadata

load_dotenv()

TOKEN = os.getenv('DADATA_TOKEN')

COMMON_KEYS = [
    'type',
    'inn',
    'ogrn',
    'name.full_with_opf',
    'name.short_with_opf',
    'address.unrestricted_value',
    'phones',
    'emails',
]

LEGAL_KEYS = [
    'management.name',
    'management.post',
    'kpp',

]

INDIVIDUAL_KEYS = [
    'name.full',
]

def get_dadata(inn):
    dadata = Dadata(TOKEN)
    data = dadata.find_by_id('party', inn)[0].get('data')

    if data.get('type') == 'LEGAL':
        keys = COMMON_KEYS + LEGAL_KEYS
    elif data.get('type') == 'INDIVIDUAL':
        keys = COMMON_KEYS + INDIVIDUAL_KEYS

    result = {}
    for path in keys:
        current_node = data
        for key_name in path.split('.'):
            if not isinstance(current_node, dict) or key_name not in current_node:
                current_node = None
                break
            current_node = current_node[key_name]
        result[path.split('.')[-1]] = current_node
    result['address'] = result.pop('unrestricted_value')

    pprint(result)
    return result

get_dadata(166013384331)
