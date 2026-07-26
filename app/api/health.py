from fastapi import APIRouter

router = APIRouter()

@router.get("/", summary="Health check", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "MeetMind service is running"}
