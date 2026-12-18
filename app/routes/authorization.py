
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.services.pdf_generator import generate_authorization_pdf


router = APIRouter(
    prefix="/authorization",
    tags=["Authorization Letter"]
)


# Admin-entered details
class AuthorizationRequest(BaseModel):

    sub_area_manager: str = Field(min_length=1)
    colliery: str = Field(min_length=1)
    area: str = Field(min_length=1)

    sales_order_number: str = Field(min_length=1)
    date: str = Field(min_length=1)

    quantity: str = Field(min_length=1)
    coal_type: str = Field(min_length=1)

    transport_partner: str = Field(min_length=1)


@router.post("/generate")
def generate_pdf(data: AuthorizationRequest):

    try:
        pdf_file = generate_authorization_pdf(
            data.model_dump()
        )

        return StreamingResponse(
            pdf_file,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                'attachment; filename="authorization_letter.pdf"'
            }
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
