# main.py
from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.templating import Jinja2Templates
from db import getDB,lifespan
from fastapi.staticfiles import StaticFiles

#from routes import router as all_routes
#from routes.upload import router as upload_router
#from routes import users


templates = Jinja2Templates(directory="templates")
app = FastAPI(lifespan=lifespan)

# Include the router
#app.include_router("routes/r", prefix="/") #mount every thing from ./routes/ to url under prefix

@app.get("/")
async def home(request:Request,db=Depends(getDB)):
	cur=await db.execute("SELECT * FROM activity order by id;")
	data= await cur.fetchall()	
	return templates.TemplateResponse(name="actlist.html", request=request,context={"data": data})


@app.get("/register/{id}")
async def read_users(id:int,request:Request, db=Depends(getDB)):
	cur=await db.execute("SELECT * FROM activity where id=%s;",(id,))
	data= await cur.fetchall()	
	return templates.TemplateResponse(name="registerForm.html", request=request,context={"data": data})


@app.post("/register")
async def stuList(id:int = Form(...), name:str=Form(...), phone:str=Form(...),request:Request, db=Depends(getDB)):
	cur=await db.execute("insert into activity (id, name, phone) values (%s,%s,%s);",(id,name,phone))
	return RedirectResponse(url="/",status_code=303) #use 303 to switch to GET

@app.get("/student/edit/{stuid}")
async def stuEdit(stuid:int,request:Request, db=Depends(getDB)):
	cur=await db.execute("SELECT * FROM students where stuid=%s",(stuid,))
	data= await cur.fetchone()
	return templates.TemplateResponse(name="studentEdit.html", request=request,context={"data": data})

@app.get("/student/delete/{stuid}")
async def stuDelete(stuid:int,request:Request, db=Depends(getDB)):
	cur=await db.execute("--DELETE FROM students where stuid=%s",(stuid,))
	return RedirectResponse(url="/students/list/template",status_code=303) #use 303 to switch to GET


@app.post("/student/update")
async def stuUpdate(stuid:int=Form(...), name:str=Form(...), height:int=Form(...), db=Depends(getDB)):
	print(stuid, name, height)
	await db.execute("update students set name=%s, height=%s where stuid=%s;", (name, height, stuid))
	return RedirectResponse(url="/students/list/template",status_code=303) #use 303 to switch to GET

@app.post("/student/insert")
async def stuUpdate(stuid:int=Form(...), name:str=Form(...), height:int=Form(...), db=Depends(getDB)):
	await db.execute("insert into students (stuid, name, height) values (%s, %s, %s);", (stuid,name, height))
	return RedirectResponse(url="/students/list/template",status_code=303) #use 303 to switch to GET


app.mount("/www", StaticFiles(directory="www"))