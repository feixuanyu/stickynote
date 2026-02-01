
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Python 后端已启动"}

@app.get("/api/test")
def get_test_data():
    return {
        "data": [
            {"word": "Efficient", "meaning": "高效的"},
            {"word": "Dynamic", "meaning": "动态的"},
            {"word": "Success", "meaning": "成功了！"}
        ]
    }

if __name__ == "__main__":
    # force_colors=True 可以帮助我们看清日志
    uvicorn.run(app, host="127.0.0.1", port=8000)
