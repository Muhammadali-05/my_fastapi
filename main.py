#1
# from fastapi import FastAPI,HTTPException
# import uvicorn
# from pydantic import BaseModel
#
# app = FastAPI()
#
# books = [
#     {
#         "id":1,
#         "title": "Asinchronnost v Python",
#         "author": "Muhammed"
#     },
#     {
#         "id":2,
#         "title": "Backend developer in Python",
#         "author":"Artem",
#     }
# ]
#
# @app.get(
#     "/books",
#     tags=["BOOKS📚 "],
#     summary="Get All Books"
#          )
# def read_books():
#     return books
#
# @app.get(
#     "/books/{book_id}",
#     tags=["BOOKS📚 "],
#     summary="Get Book by id"
#         )
# def get_book(book_id:int):
#     for book in books:
#         if book["id"]== book_id:
#             return book
#     raise HTTPException(status_code=404,detail="Book is not found")
#
# class NewBook(BaseModel):
#     title: str
#     author:str
#
# @app.post(
#     "/books",
#     tags=["BOOKS📚 "],
#         )
# def create_book(new_book:NewBook):
#     books.append({
#         "id": len(books)+1,
#         "title":new_book.title,
#         "author":new_book.author
#                 })
#     return {"success":True, "message": "Book created successfully"}

#
#
# if __name__ == "__main__":
#     uvicorn.run("main:app", reload=True)
from pydantic_core.core_schema import BoolSchema
# #3
# from fastapi import FastAPI
# from pydantic import BaseModel, Field, ConfigDict,EmailStr
#
# app = FastAPI()
#
# data= {
#     "email": "md@gmail.ru",
#     "bio": None,
#     "age":12
# }
#
# class UserSchema(BaseModel):
#     email: EmailStr
#     bio: str | None = Field(max_length=100)
#     age: int
#     model_config = ConfigDict(extra='forbid')
#
#
# users=[]
#
# @app.post("/users")
# def create_user(user: UserSchema):
#     users.append(user)
#     return {"ok": True, "msg": "User created successfully!"}
#
# @app.get("/users")
# def get_user():
#     return users


#4
# from sqlalchemy.ext.asyncio  import create_async_engine,async_sessionmaker,AsyncSession
# from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
# from fastapi import FastAPI,Depends
# from pydantic import BaseModel
# from typing import Annotated
#
# app = FastAPI()
#
# engine = create_async_engine('sqlite+aiosqlite:///books.db')
#
# new_session = async_sessionmaker(engine, expire_on_commit=False)
# async def get_session():
#     async with new_session() as session:
#         yield session
#
# SessionDep=Annotated[AsyncSession,Depends(get_session)]
#
#
# class Base(DeclarativeBase):
#     pass
#
# class BookModel(Base):
#     __tablename__="books"
#
#     id:Mapped[int]=mapped_column(primary_key=True)
#     title:Mapped[str]
#     author:Mapped[str]
#
# @app.post("/setup_database")
# async def setup_database():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.drop_all)
#         await  conn.run_sync(Base.metadata.create_all)
#     return {"ok":True}
#
# class BookAddSchema(BaseModel):
#     title:str
#     author:str
#
# class BookSchema(BookAddSchema):
#     id:int
#
#
#
# @app.post("/books")
# async def add_books(data:BookAddSchema,session:SessionDep):
#     new_book=BookModel(
#         title = data.title,
#         author = data.author,
#     )
#     session.add(new_book)
#     await session.commit()
#     return {"ok": True}
#
# @app.get("/books")
# async def get_books():
#     ...


#5
# from fastapi import FastAPI,HTTPException
# from authx import AuthX,AuthXConfig
# from pydantic import BaseModel
#
# app = FastAPI()
#
# config = AuthXConfig()
# config.JWT_SECRET_KEY = "SECRET"
# config.JWT_ACCESS_COOKIE_NAME= "my_access_token"
# config.JWT_TOKEN_LOCATION = ["cookies"]
#
# security= AuthX(config=config)
#
# class UserLoginSchema(BaseModel):
#     username:str
#     password:str
#
# @app.post("/login")
# def login(creds:UserLoginSchema):
#     if creds.username == "test" and creds.password == "test":
#         token = security.create_access_token(uid="123")
#         return {"access_token": token}
#     raise HTTPException(status_code=401, detail="Incorrect username or password")
#
# @app.post("/protected")
# def protected():
#     ...

# from fastapi import FastAPI, File, UploadFile
#
# app= FastAPI()
#
# @app.post("/files")
# async def upload_file(uploaded_file: UploadFile):
#     file= uploaded_file.file
#     filename = uploaded_file.filename
#     with open(filename, "wb") as f:
#         f.write(file.read())

####################################################################
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/users", tags=["Пользователи"], summary="Получить пользователей" )
async def get_users():
    return [{"id":1,"name": "Artem"}]

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)



