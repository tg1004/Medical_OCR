from backend.src.parser_prescription import  PrescriptionParser
import pytest

@pytest.fixture
def doc():
    document_text = '''
    Dr John >mith, M.D

    2 Non-Important street,
    New York, Phone (900)-323- ~2222

    Name:  Virat Kohli Date: 2/05/2022

    Address: 2 cricket blvd, New Delhi

    | Omeprazole 40 mg

    Directions: Use two tablets daily for three months

    Refill: 3 times
    '''
    return PrescriptionParser(document_text)
@pytest.fixture
def doc_empty():
    return PrescriptionParser('')
def test_get_name(doc,doc_empty):
    assert doc_empty.get_field('patient_name')==None
    assert doc.get_field('patient_name')=='Virat Kohli'

def test_get_address(doc):

    assert doc.get_field('patient_address')=='2 cricket blvd, New Delhi'

def test_get_medicine(doc):

    assert doc.get_field('patient_medicine')=='Omeprazole 40 mg'

def test_parse(doc,doc_empty):
    record_virat=doc.parse()
    assert record_virat['patient_name']=="Virat Kohli"
    assert record_virat['patient_address']=="2 cricket blvd, New Delhi"
    assert record_virat['patient_medicine']=="Omeprazole 40 mg"
    assert record_virat['directions']=="Use two tablets daily for three months"
    assert record_virat['medicine_refill']=="3 times"

    record_empty=doc_empty.parse()
    assert record_empty=={
        'patient_name':None,
        'patient_address':None,
        'patient_medicine':None,
        'directions':None,
        'medicine_refill':None
    }

