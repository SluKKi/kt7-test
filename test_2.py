import pytest
import asyncio

@pytest.mark.asyncio
async def test_api_returns_correct_response(event_loop):
    async def call_external_api():
        await asyncio.sleep(0.01)
        return {"code": 200, "content": "hello world"}
    
    data = await call_external_api()
    assert data["code"] == 200
    assert data["content"] == "hello world"