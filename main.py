from api import coach, goals, transactions, users
from fastapi import FastAPI

app = FastAPI(
    title="My Wealth coach",
    # description="API with MongoDB Atlas",
    version="1.0.0",
)


# @app.on_event("startup")
# async def startup():
#     print("Connected to MongoDB Atlas")


# @app.on_event("shutdown")
# async def shutdown():
#     client.close()
#     print("MongoDB connection closed")


app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(goals.router, prefix="/goals", tags=["Goals"])
app.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])
app.include_router(coach.router, prefix="/coach", tags=["Coach"])


# Health check
@app.get("/")
def root():
    return {"status": "running"}
