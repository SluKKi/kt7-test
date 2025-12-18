import pytest
import asyncio

@pytest.mark.asyncio
async def test_promise_rejects_with_exception(event_loop):
    async def throw_error():
        await asyncio.sleep(0.01)
        raise ConnectionError("Network error")
    
    with pytest.raises(ConnectionError) as error:
        await throw_error()
    
    assert "Network error" in str(error.value)