from fastapi import FastAPI, Request, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import logging
import os
from utils import convert_image_to_base64_and_test, test_with_base64_data
from groq import Groq
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

app = FastAPI(title="Leaf Disease Detection API", version="1.0.0")

@app.post('/disease-detection-file')
async def disease_detection_file(file: UploadFile = File(...)):
    """
    Endpoint to detect diseases in leaf images using direct image file upload.
    Accepts multipart/form-data with an image file.
    """
    try:
        logger.info("Received image file for disease detection")
        
        # Read uploaded file into memory
        contents = await file.read()
        
    # Process file directly from memory
        result = convert_image_to_base64_and_test(contents)
        
    # No cleanup needed since file is not saved locally
        
        if result is None:
            raise HTTPException(status_code=500, detail="Failed to process image file")
        logger.info("Disease detection from file completed successfully")
        return JSONResponse(content=result)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in disease detection (file): {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.post("/chat")
async def chat(request: Request):
    """
    Endpoint for chatbot interactions about leaf diseases.
    Accepts JSON with 'message' field containing user query.
    """
    try:
        data = await request.json()
        user_message = data.get("message", "").strip()

        if not user_message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        logger.info(f"Received chat message: {user_message[:50]}...")

        # Create chat prompt focused on leaf diseases
        system_prompt = """You are a helpful agricultural assistant specializing in plant diseases, particularly leaf diseases. You can provide information about:

- Common leaf diseases (fungal, bacterial, viral, pest-related)
- Symptoms and identification
- Causes and prevention
- Treatment recommendations
- Plant care tips
- Agricultural best practices

Keep responses informative, accurate, and focused on plant health. If asked about non-plant topics, politely redirect to plant-related questions."""

        # Make API call to Groq
        completion = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Using a stable text model for chat
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_tokens=512,
            top_p=1,
            stream=False
        )

        bot_response = completion.choices[0].message.content.strip()
        logger.info("Chat response generated successfully")

        return JSONResponse(content={"response": bot_response})

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/")
async def root():
    """Root endpoint providing API information"""
    return {
        "message": "Leaf Disease Detection API",
        "version": "1.0.0",
        "endpoints": {
            "disease_detection_file": "/disease-detection-file (POST, file upload)",
            "chat": "/chat (POST, JSON with message field)"
        }
    }
