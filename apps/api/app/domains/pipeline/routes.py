from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.pipeline.schemas import PipelineBoardStage, PipelineMoveRequest, PipelineStageRead
from app.domains.pipeline.service import get_board, list_stages, move_lead

router = APIRouter(prefix="/api/pipeline", tags=["pipeline"])


@router.get("/stages", response_model=list[PipelineStageRead])
def stages(db: Session = Depends(get_db)) -> list[PipelineStageRead]:
    # TODO: attach auth dependency for role-based access
    return list_stages(db)


@router.get("/board", response_model=list[PipelineBoardStage])
def board(db: Session = Depends(get_db)) -> list[PipelineBoardStage]:
    # TODO: attach auth dependency for role-based access
    return get_board(db)


@router.post("/move", status_code=status.HTTP_200_OK)
def move(payload: PipelineMoveRequest, db: Session = Depends(get_db)) -> dict[str, str]:
    # TODO: attach auth dependency for role-based access
    try:
        move_lead(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    return {"status": "ok"}
