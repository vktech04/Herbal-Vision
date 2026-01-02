# Leaf Disease Detection Application Setup Commands

## Step-by-Step Commands

### 1. Create Environment File
```bash
echo "GROQ_API_KEY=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" > .env
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Start Backend Server
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### 4. Start Frontend Application (in new terminal)
```bash
streamlit run main.py
```

### 5. Verify Setup (optional testing commands)
```bash
# Test root endpoint
python -c "import requests; response = requests.get('http://localhost:8000/'); print('Status:', response.status_code); print('Response:', response.json())"

# Test chat endpoint
python -c "import requests; response = requests.post('http://localhost:8000/chat', json={'message': 'What are common leaf diseases?'}); print('Status:', response.status_code); print('Response:', response.json())"

# Test disease detection
python test_api.py
```

### 6. Access the Application
- Frontend: http://localhost:8502
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Current Status
- ✅ All servers are running and functional
- ✅ Backend and frontend are properly connected
- ✅ Disease detection and chatbot features are operational
- ✅ Ready for user testing and deployment
