# Program that Labels data Positive/Negative accessing it's credibility and then giving it to a ML model for traning.

from fastapi import FastAPI, HTTPException, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from typing import Optional
from pydantic import BaseModel
import json
import uuid
import os


app=FastAPI()
template=Jinja2Templates(directory="templates")
database_file="data/database.json"


#Loads data from (database.json) file.
def load_data():
    if not os.path.exists(database_file):
        return[]
    
    try:
        with open(database_file,'r') as db:
            return json.load(db)
        
    except json.JSONDecodeError: #Raising error if the file don't load for any reason.
        return[]


#This function writes the data to database.json from database list.
def save_data():

    try:
        with open(database_file,"w")as db:
            json.dump(database,db,indent=4)

    except IOError as e:
        print(f"Error saving data: {e}")


database = load_data()


class DataItem(BaseModel):
    id:str
    text:str 
    label:Optional[str]=None #Not bool because if sample data is other then positive or negative(neutral,irrelevant).


#This functions breaks the uploaded json data into seprate sentences and adds them to database list.
@app.post("/upload")
async def file_upload(file:UploadFile=File(...)):

    content=await file.read()
    lines=content.decode("utf-8").splitlines()
    count=0

    for line in lines:
        if line.strip():
            new_item={"id":str(uuid.uuid4()),"text":line,"label":None}
            database.append(new_item)
            count+=1

    save_data()
    return{"message": f"{count} Items added Successfully!"}


# This function fetches the unlabled items from the global database list in the code.
def unlabeled_item():
    for item in database:
        if item["label"] is None:
            return item
        
    return None


#This is the UI which sends variables to (labeler.html).
@app.get("/", response_class=HTMLResponse)
def item_labeler_ui(request:Request):

    ul_item=unlabeled_item()

    if ul_item is None:
        return template.TemplateResponse("labeler.html",{"request":request,"done":True})

    return template.TemplateResponse("labeler.html",{"request":request,"item":ul_item,"done":False})


#This function allows user to lable the data and after that redirects the user to lable data again.
@app.post("/item-labeler/{item_id}")
def item_labeler(item_id:str,label:str=Form(...)):

    for item in database:
        if item_id==item["id"]:
            item["label"]=label
            save_data()
            return RedirectResponse(url="/",status_code=302)
        
    return HTTPException(status_code=404,detail={"message":f"ID ({item_id}) is Invalid!."})


#This function allow the user to download the updated data(Only gets the Labeled Data).
@app.get("/download-data")
def data_downloader():

    labeled_data=[item for item in database if item["label"] is not None] 
    all_items = 'data/all_items.json' #Seprate name so that all unlabeled data is not deleted.

    with open(all_items,"w") as db:
        json.dump(labeled_data,db,indent=4)  #Converts the python List format into JSON format.

    return FileResponse(all_items,filename="model-training_data.json")