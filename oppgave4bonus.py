liste = [6, 5.0, 3.5, 'førtifem', '2.4']

for innhold in liste:
    dataType = type(innhold)
    print(f"{innhold} regnes av python som {dataType}")
    

print('''
      Hvor 'int' er heltall, 
      float er flyttall(desimaltall) 
      og str er en (tekst-)streng
      ''')
      