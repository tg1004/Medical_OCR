import re

from backend.src.parser_generic import  MedicalDocParser

class PatientDetailsParser(MedicalDocParser):
    def __init__(self,text):
        MedicalDocParser.__init__(self,text)

    def parse(self):
        return{
                'patient_name':self.get_fields('patient_name'),
                'patient_number':self.get_fields('patient_number'),
                'Hepatitis_vacc_status':self.get_fields('Hepatitis_vacc_status'),
                'medical_problem':self.get_fields('medical_problem')
        }


    def get_fields(self,feild_name):
        patient_dict={
            'patient_name':{'pattern':r"Date\n(.*)May",'flags':0},
            'patient_number':{'pattern':r"\(\d{3}\) \d{3}-\d{4}",'flags':0},
            'Hepatitis_vacc_status':{'pattern':r"Have you had the Hepatitis B vaccination\?\s*[\‘']?\s*(\w+)",'flags':0},
            'medical_problem':{'pattern':r"List any Medical Problems .*?:(.*)",'flags':re.DOTALL}
        }
        patient_obj=patient_dict.get(feild_name)
        if patient_obj:
            match=re.findall(patient_obj['pattern'],self.text,flags=patient_obj['flags'])
            if len(match)>0:
                return match[0].strip()
        return None

if __name__=='__main__':
        document_text='''
        47/12/2020

Patient Medical Record

Patient Information Birth Date
Kathy Crawford May 6 1972
(737) 988-0851 Weight
9264 Ash Dr 95
New York City, 10005 .
United States Height:
190
In Case of Emergency
m _ a _
Simeone Crawford 9266 Ash Dr
New York City, New York, 10005
Home phone United States
(990) 375-4621
Work phone
Genera! Medical History

Chicken Pox (Varicella):

IMMUNE

Have you had the Hepatitis B vaccination?

No

List any Medical Problems (asthma, seizures, headaches):

Migraine'''
        pp=PatientDetailsParser(document_text)
        print(pp.parse())



