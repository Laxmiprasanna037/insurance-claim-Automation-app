import re

FIELD_PATTERNS = {
    "policy_number": [
        r'policy\s*number[:\s]*([A-Z0-9\-]+)',
        r'policy\s*no[:\s]*([A-Z0-9\-]+)',
        r'\bpolicy[:\s]*([A-Z0-9\-]+)'
    ],
    "claim_number": [
        r'claim\s*number[:\s]*([A-Z0-9\-]+)'
    ],
    "date_of_birth": [
        r'date\s*of\s*birth[:\s]*([0-9]{2}/[0-9]{2}/[0-9]{4})',
        r'\bdob[:\s]*([0-9]{2}/[0-9]{2}/[0-9]{4})'
    ],
    "admission_date": [
        r'admission\s*date[:\s]*([0-9]{2}/[0-9]{2}/[0-9]{4})'
    ],
    "discharge_date": [
        r'discharge\s*date[:\s]*([0-9]{2}/[0-9]{2}/[0-9]{4})'
    ],
    "patient_name": [
        r'patient\s*name[:\s]*([A-Za-z,\s]+)',
        r'name\s*of\s*patient[:\s]*([A-Za-z,\s]+)',
        r'\bpatient[:\s]*([A-Za-z,\s]+)'
    ],
    "insured_name": [
        r'insured\s*name[:\s]*([A-Za-z,\s]+)',
        r'name\s*of\s*insured[:\s]*([A-Za-z,\s]+)',
        r'\binsured[:\s]*([A-Za-z,\s]+)'
    ]
}


def extract_fields(text):
    result={}
    lines=text.lower().split('\n')
    for field,patterns in FIELD_PATTERNS.items():
        for pattern in patterns:
            for line in lines:
                match=re.search(pattern,line)
                if match:
                    result[field]=match.group(1).strip().title()
                    break
            if field in result:break
    return result
