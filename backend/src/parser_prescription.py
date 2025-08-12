import re

from backend.src.parser_generic import MedicalDocParser


class PrescriptionParser(MedicalDocParser):
    def __init__(self,text):
        MedicalDocParser.__init__(self,text)

    def parse(self):
        return{
            'patient_name':self.get_field('patient_name'),
            'patient_address':self.get_field('patient_address'),
            'patient_medicine':self.get_field('patient_medicine'),
            'directions':self.get_field('directions'),
            'medicine_refill':self.get_field('medicine_refill')

        }
    def get_field(self,field_name):
        patient_dict={
            'patient_name':{'pattern': r"Name:(.*)Date",'flags':0} ,
            'patient_address':{'pattern': r"Address:(.*)\n",'flags':0} ,
            'patient_medicine':{'pattern': r"Address[\s\S]*?\|\s*(.*?)\s*\n[\s\S]*?Directions",'flags':0} ,
            'directions':{'pattern':r"Directions:(.*)\n",'flags':0} ,
            'medicine_refill': {'pattern': r"Refill:(.*)",'flags':0}
        }

        pattern_object=patient_dict.get(field_name)
        if pattern_object:
            matches=re.findall(pattern_object['pattern'],self.text,flags=pattern_object['flags'])
            if len(matches)>0:
                return matches[0].strip()
        return None


if __name__=='__main__':
    document_text='''
    Dr John >mith, M.D

2 Non-Important street,
New York, Phone (900)-323- ~2222

Name:  Virat Kohli Date: 2/05/2022

Address: 2 cricket blvd, New Delhi

| Omeprazole 40 mg

Directions: Use two tablets daily for three months

Refill: 3 times
    '''
    pp=PrescriptionParser(document_text)
    print(pp.parse())