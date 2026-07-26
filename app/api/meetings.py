from fastapi import APIRouter

router = APIRouter()

@router.post("/start", summary="Start meeting recording")
def start_meeting():
    return {"message": "Recording started (placeholder)"}

@router.post("/stop", summary="Stop meeting recording")
def stop_meeting():
    return {"message": "Recording stopped (placeholder)"}

@router.get("/{meeting_id}/transcript", summary="Get meeting transcript")
def get_transcript(meeting_id: str):
    return {"meeting_id": meeting_id, "transcript": "Placeholder transcript"}
