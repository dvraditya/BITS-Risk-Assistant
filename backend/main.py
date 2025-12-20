from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import ValidationError
import json
from backend.graph import app_graph
from backend.schemas import ShopDetails, ReviewResult

app = FastAPI(title="Shop Risk Assessment API")

@app.post("/assess", response_model=ReviewResult)
async def assess_shop(
    file: UploadFile = File(...),
    data: str = Form(...)
):
    """
    Assess the risk of a shop based on the image and provided details.

    - **file**: The image of the shop.
    - **data**: A JSON string containing the shop details (ShopDetails schema).
    """
    # 1. Parse the JSON data
    try:
        json_data = json.loads(data)
        shop_details = ShopDetails(**json_data)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON format in 'data' field.")
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors())

    # 2. Read the image file
    try:
        image_bytes = await file.read()
        mime_type = file.content_type or "image/jpeg"
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to read image file.")

    # 3. Invoke LangGraph
    initial_state = {
        "user_input": shop_details,
        "image_data": image_bytes,
        "mime_type": mime_type,
        "extracted_details": None,
        "review_result": None
    }

    result = app_graph.invoke(initial_state)

    if not result.get("review_result"):
        raise HTTPException(status_code=500, detail="Processing failed to produce a result.")

    return result["review_result"]

@app.get("/health")
def health_check():
    return {"status": "ok"}
