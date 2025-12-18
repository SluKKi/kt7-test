import pytest
import asyncio

@pytest.mark.asyncio
async def test_async_task_in_thread(event_loop):
    async def long_calculation():
        await asyncio.sleep(0.01)
        return 100
    
    answer = await long_calculation()
    assert answer == 100