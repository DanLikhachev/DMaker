import os
from io import BytesIO

from docxtpl import DocxTemplate

from models import Company, Subject, Document

def make_context(company_inn, subject_name, document_id):
    company = Company.get_by_id(company_inn)
    subject = Subject.get(Subject.name == subject_name)
    document = Document.get_by_id(document_id)

    context = {}
    context.update(dict(company))
    context.update(dict(subject))
    context.update(dict(document))
    return context

def make_doc(doc_type):
    path = f'{doc_type}/Договор аренды открытой площадки (без переменной части)'
    docs = os.listdir(folder)
    for template in docs:
        doc = DocxTemplate(template)
        context = make_context()
        doc.render(context)
        
        stream = BytesIO()
        doc.save(stream)
        stream.seek(0)
        print('done')

        return stream
