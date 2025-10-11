from dotenv import load_dotenv

load_dotenv()
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from app.agents.restaurant_agent import agent_executor

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")


# Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Chat endpoint
@app.post("/api/chat", response_class=JSONResponse)
async def chat(request: Request):
    try:
        data = await request.json()
        user_input = data.get("input", "").strip()
        chat_history = data.get("chat_history", "")

        response = agent_executor.invoke(
            {"input": user_input, "chat_history": chat_history}
        )
        reply_text = response.get("output") if isinstance(response, dict) else str(response)
        return {"reply": reply_text}

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
