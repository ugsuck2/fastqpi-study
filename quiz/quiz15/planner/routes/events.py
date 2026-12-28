

"""
GET  /event/        전체조회
GET  /event/{id}    단건조회
POST /event/new     생성
DELETE /event/{id}  단건삭제
DELETE /event/      전체삭제

"""


from fastapi import APIRouter,HTTPException,status,Path,Query
from models.events import Event,EventUpdate
from typing import Annotated
from routes.users import users

event_router = APIRouter()

events: list[Event] = []


#response_model 지정
# -> 응답 타입 list[Event] 모델로 응답시 fastapi 가 json 포멧 변환해서 반환
@event_router.get('/event')
def get_all_events() -> list[Event]:
    return events


@event_router.get('/')
def get_event_location(location: str | None =  None,
                        limit: int = Query(default=10,ge=1,le=100)) -> list[Event]:
    result = events
    if location is not None:
        result = [e for e in result if e.location == location]
    return result[:limit]


@event_router.post('/new', status_code=status.HTTP_201_CREATED)
def create_event(event: Event, email: str) -> dict:
    if email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="회원이 존재하지 않습니다")
    for e in events:
        if e.id == event.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="이미 존재하는 id입니다")
    events.append(event)
    users[email].events.append(event)
    return {"message": "이벤트 등록 성공"}



@event_router.get('/search')
def search_event(tag: str) -> list[str]:
    result = [e for e in events if tag in e.tags]
    return result


@event_router.put('/{id}')
def update_event(id: int, body : EventUpdate) -> Event:
    for event in events:
            if event.id == id:
                data = body.model_dump(exclude_unset=True)
                for key, value in data.items():
                    setattr(event, key, value)
                return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                    detail="이벤트가 존재하지 않습니다")
# prefix='/event'
@event_router.get('/{id}')
def get_event(id: int) -> Event:
    for event in events:
        if event.id == id:
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다")


@event_router.delete("/{id}")
def delete_event(id: int) -> dict:
    for event in events:
            if event.id == id:
                events.remove(event)
                return {"message":"이벤트 삭제 성공"}
            
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="이벤트가 존재하지 않습니다")

@event_router.delete('/')
def delete_all_events() -> dict:
    events.clear()
    return {"message":"이벤트 전체 삭제 성공"}