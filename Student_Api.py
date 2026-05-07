from fastapi import FastAPI,HTTPException,Path,Query
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import Annotated,Optional
import json


# cd PROJECTS_FASTAPI   cd Student_Management    python -m uvicorn Student_Api:app --reload

app = FastAPI()

def load_data():
  with open ('Students.json' , 'r' ) as f:
   data= json.load(f)
   return data


def save_data(data):
  with open ('Students.json','w') as f:
    json.dump(data,f)



@app.get('/')
def home ():
  return{'message':' Welcome to Students Dashboard'}


@app.get('/students')
def stds():
   data = load_data()

   return data

@app.get('/students/{search_std}')
def find_std(search_std:str=Path(...,description='Enter student id',example='Std01')):
   data= load_data()
   if search_std in data:
    return data[search_std]
   raise HTTPException(status_code=400,detail='Student not found')




@app.get('/sort')
def sort_stds(findout_std:str= Query(...,description='sort students on the basis of class, age,state,city'),
              order:str=Query('asc',description='sort students in any order')):
  
  valid_entries=['class','age','city','State']
  if  findout_std not in valid_entries:
      raise HTTPException(status_code=400,detail=f"invalid entry inserted , plz enter valid entery from{valid_entries}")
  if order not in ['asc','dcs']:
    raise HTTPException(status_code=400,detail=f'Enter valid order')
   
  data = load_data()
  sorted_std= sorted(data.values(),key=lambda x:x.get(findout_std,0) ,reverse=order=='dsc')
  return sorted_std




class StdData(BaseModel):
   id :        Annotated[str, Field(...,description='Enter id of the student')]
   name:       Annotated[str, Field(...,description='Enter name of the student')]
   FatherName: Annotated[str, Field(...,description='Enter Fathername of the student')]
   section:    Annotated[str, Field(...,description='Enter section of the student')]
   grade:      Annotated[int, Field(...,description='Enter grade of the student')]
   age :       Annotated[int, Field(...,description='Enter age of the student')]
   country:   Annotated[str, Field(...,description='Enter country name of the student')]
   state :     Annotated[str, Field(...,description='Enter state name of the student')]
   city:       Annotated[str, Field(...,description='Enter city name of the student')]
   citizen_number : Annotated[int, Field(...,description='Enter citizen number of the student')]
  

@app.post('/addstd')
def add_std(std_data:StdData):
   data = load_data()
   if std_data.id in data:
       raise HTTPException(status_code=400,detail='Student already exists')
   data[std_data.id]= std_data.model_dump(exclude=['id'])
   save_data(data)

   return JSONResponse(status_code=201,content={'message':'Student added successfully'})



class UpdateStd(BaseModel):
   name:    Annotated[Optional [str],Field(default='None')]
   FatherName:  Annotated[Optional [str],Field(default='None')]
   section:    Annotated[Optional [str],Field(default='None')]
   grade:      Annotated[Optional [int],Field(default='None')]
   age :       Annotated[Optional [int],Field(default='None')]
   country:    Annotated[Optional [str],Field(default='None')]
   state :     Annotated[Optional [str],Field(default='None')]
   city:       Annotated[Optional [str],Field(default='None')]
   citizen_number:  Annotated[Optional [int],Field(default='None')]


@app.put('/update{std_id}')
def updtation(std_id:str, update_std:UpdateStd):
  data=load_data()

  if std_id not in data:
    raise HTTPException(status_code=400,detail='Student not found')
  
  existing_std= data[std_id]
  updated_data= update_std.model_dump(exclude_unset=True)

  for key,value in updated_data.items():
    existing_std[key]=value
   
  save_data(data)
  return JSONResponse(status_code=201,content={'message':'Student data updated successfully'}) 


@app.delete('/delete{std_id}')
def delete_std(std_id:str):
  data= load_data()
  if std_id not in data:
    raise HTTPException(status_code=404, detail='Student not found')
  del data[std_id]
  save_data(data)
  return JSONResponse(status_code=201,content={'message':'Student removed'})