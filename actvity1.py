student_data = {
    'id1':
    {'name':['Zaheen'],
     'class': ['VII'],
     'subject_integration': ['english, math, science']},
     
    'id2':
    {'name':['Munaisha'],
     'class': ['VII'],
     'subject_integration': ['english, math, science']},
    'id3':
    {'name':['Jumainah'],
     'class': ['VII'],
     'subject_integration': ['english, math, science']},
    'id4':
    {'name':['Abeera'],
     'class': ['VII'],
     'subject_integration': ['english, math, science']},
}

result = {}
for key, value in student_data.items():
    if value not in result.values():
        result[key]= value
print(result)