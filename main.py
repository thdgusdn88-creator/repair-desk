# =====================================================
# 수리 조회 API · main.py
# 할 일: 앱(app)을 만들고, routers/repairs.py의 router를 연결해요.
# 실행: uv run fastapi dev  →  http://127.0.0.1:8000/docs
# =====================================================

# ---------- 1단계 ----------
# fastapi에서 FastAPI를 import
from fastapi import FastAPI

# ---------- 3단계 ----------
# routers 폴더의 repairs를 import
from routers import repairs

# ---------- 1단계 ----------
# FastAPI 앱 만들기. 변수 이름은 반드시 app (서버와 check.py가 이 이름을 찾아요)
app = FastAPI()

# ---------- 3단계 ----------
# app을 만든 줄 바로 아래에서 repairs.router 연결
app.include_router(repairs.router)


# ---------- 1단계 ----------
# GET / 만들기
@app.get("/")
def home():
    return {"message": "수리점 API예요"}

# 확인: /docs에서 GET / → 200, {"message": "수리점 API예요"}