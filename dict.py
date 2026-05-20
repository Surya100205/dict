Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}
a={"name":"pooja","year":2026,"month":"may}
   
SyntaxError: unterminated string literal (detected at line 1)
a={"name":"pooja","year":2026,"month":"may"}
   
a
   
{'name': 'pooja', 'year': 2026, 'month': 'may'}
a["name"]
   
'pooja'
a["pooja"]
   
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a["pooja"]
KeyError: 'pooja'
a.keys()
   
dict_keys(['name', 'year', 'month'])
a.values()
   
dict_values(['pooja', 2026, 'may'])
a.items()
   
dict_items([('name', 'pooja'), ('year', 2026), ('month', 'may')])
a.update({"year":2026})
   
a
   
{'name': 'pooja', 'year': 2026, 'month': 'may'}
a.update({"year":2028})
   
a
   
{'name': 'pooja', 'year': 2028, 'month': 'may'}

a={"city":"vja"}
   
a.setdefault("name","pooja")
   
'pooja'
a
   
{'city': 'vja', 'name': 'pooja'}
a.pop()
   
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.popitem()
   
('name', 'pooja')
a
   
{'city': 'vja'}

a={"city":"vja","state":"APTDP"}
   
a.copy()
   
{'city': 'vja', 'state': 'APTDP'}
a.get("city")
   
'vja'
a.clear()
   
a
   
{}\
a
   
{}
b={}
   
b.update({"name":"pooja"})
   
>>> b
...    
{'name': 'pooja'}
>>> 
>>> a={"idnos":[10,20,30],"names":["ganesh","street","mahesh","marks":[60,70,80]}
...    
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> a={"idnos":[10,20,30],"names":["ganesh","street","mahesh"],"marks":[60,70,80]}
...    
>>> print(a)
...    
{'idnos': [10, 20, 30], 'names': ['ganesh', 'street', 'mahesh'], 'marks': [60, 70, 80]}
>>> type(a)
...    
<class 'dict'>
>>> a.keys()
...    
dict_keys(['idnos', 'names', 'marks'])
>>> a.values()
...    
dict_values([[10, 20, 30], ['ganesh', 'street', 'mahesh'], [60, 70, 80]])
>>> a.items()
...    
dict_items([('idnos', [10, 20, 30]), ('names', ['ganesh', 'street', 'mahesh']), ('marks', [60, 70, 80])])
>>> a
...    
{'idnos': [10, 20, 30], 'names': ['ganesh', 'street', 'mahesh'], 'marks': [60, 70, 80]}
>>> print(a)
...    
{'idnos': [10, 20, 30], 'names': ['ganesh', 'street', 'mahesh'], 'marks': [60, 70, 80]}
>>> len(a)
...    
3
>>> count(a)
...    
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.index("name")
...    
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a.index("name")
AttributeError: 'dict' object has no attribute 'index'
\
>>> a
...    
{'idnos': [10, 20, 30], 'names': ['ganesh', 'street', 'mahesh'], 'marks': [60, 70, 80]}
