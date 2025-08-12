from pdf2image import convert_from_path
import pytesseract
from backend.src import util
from backend.src.parser_prescription import PrescriptionParser
from backend.src.parser_patient_details import PatientDetailsParser
POPPLER_PATH=r'E:\PythonCourse\poppler-24.08.0\Library\bin'
pytesseract.pytesseract.tesseract_cmd=r'C:\Program Files\Tesseract-OCR\tesseract.exe'
def extract(file_path,file_format):
    pages = convert_from_path(file_path,poppler_path=POPPLER_PATH)

    document_text=''

    processesd_img=util.preprocess_image(pages[0])
    text = pytesseract.image_to_string(processesd_img, lang='eng')
    document_text='\n' + text


    if file_format=='prescription':
        extracted_data=PrescriptionParser(document_text).parse()
    elif file_format=='pateint_details':
        extracted_data=PatientDetailsParser(document_text).parse()
    else:
        raise Exception('Invalid file format')
    return extracted_data



if __name__=='__main__':
    data=extract('../resources/patient_details/pd_2.pdf','pateint_details')
    print(data)