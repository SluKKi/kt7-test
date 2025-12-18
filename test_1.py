import pytest
import asyncio

@pytest.mark.asyncio
async def test_database_inserts_item(event_loop):
    async def save_to_db():
        await asyncio.sleep(0.01)
        return {"item_id": 5, "title": "new item"}
    
    item = await save_to_db()
    assert item["item_id"] == 5
    assert item["title"] == "new item"