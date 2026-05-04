from fastapi import FastAPI

app = FastAPI(
    title="salefollow-ai",
    description="企业销售拜访纪要与跟进 Agent 系统",
    version="0.0.1",
)


@app.get("/test")
async def test():
    return {"message": "Hello World"}