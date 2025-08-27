class TestData_Paramaterize:
    data = ('name, email ,password, gender', [('satish', 'satishec2017@gmail.com', 'Test', 'Female'),
             ('satishKush', 'kushsatishec2017@gmail.com', 'KushTest', 'Female')])

    data1 = [('satish', 'satishec2017@gmail.com', 'Test', 'Female')]

    fixtureData = [{'name': 'Satish', 'email': '"satishec2017@gmail.com"'}]