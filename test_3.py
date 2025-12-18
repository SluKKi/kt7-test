import pytest
import asyncio

@pytest.mark.asyncio
async def test_promise_resolves_correctly(event_loop):
    async def get_number():
        await asyncio.sleep(0.01)
        return 42
    
    value = await get_number()
    assert value == 42