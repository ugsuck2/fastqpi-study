from fastapi import  FastAPI,status,HTTPException,Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI()

accounts = {'hong':10000}

class Account(BaseModel):
    owner : str
    balance : int

@app.get('/accounts/{owner}')
def get_account(owner:str) -> dict:
    if owner not in accounts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="계좌가 없습니다")
    return {"owner": owner, "balance": accounts[owner]}


@app.post('/accounts',status_code=status.HTTP_201_CREATED)
def create_account(account:Account) -> dict :
    if account.owner in accounts:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 있는 계좌입니다")
    accounts[account.owner] = account.balance
    return {"owner":account.owner,"balance":account.balance}

class InsufficientBalanceError(Exception):
    def __init__(self, balance:int,requested:int):
        self.balance = balance
        self.requested = requested


# @app.post('/accounts/{owner}/withdraw')
# def withdraw_accounts(owner: str, amount: int) -> dict:
#     if amount <= 0:
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
#                             detail="출금액은 0보다 커야 합니다")
#     if amount > accounts[owner]:
#         raise InsufficientBalanceError(balance=accounts[owner],requested=amount)
#     accounts[owner] -= amount
#     return {"owner": owner, "balance": accounts[owner]}


@app.exception_handler(InsufficientBalanceError)
async def insufficient_handler(request: Request, exc: InsufficientBalanceError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": "INSUFFICIENT_BALANCE",
                "balance": exc.balance,
                "requested": exc.requested})

class Transfer(BaseModel):
    sender: str
    receiver: str
    amount: int

def withdraw(owner: str, amount: int) -> None:
    if owner not in accounts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="계좌가 없습니다")
    if amount <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="출금액은 0보다 커야 합니다")
    if amount > accounts[owner]:
        raise InsufficientBalanceError(balance=accounts[owner], requested=amount)
    accounts[owner] -= amount

@app.post('/accounts/{owner}/withdraw')
def withdraw_from_accounts(owner: str, amount: int) -> dict:
    withdraw(owner, amount)
    return {"owner": owner, "balance": accounts[owner]}

@app.post('/transfer')
def transfer(data: Transfer) -> dict:
    if data.sender not in accounts or data.receiver not in accounts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="계좌가 없습니다")
    withdraw(data.sender, data.amount)
    accounts[data.receiver] += data.amount
    return {"sender": data.sender, "receiver": data.receiver, "amount": data.amount}