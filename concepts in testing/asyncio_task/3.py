import pytest
import pytest_asyncio
import aiohttp

# ✅ FIXED
@pytest_asyncio.fixture
async def session():
    async with aiohttp.ClientSession() as s:
        yield s

@pytest_asyncio.fixture
async def auth_token():
    return "dummy_token"


@pytest.mark.asyncio
async def test_get_user(session, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    async with session.get("https://httpbin.org/get", headers=headers) as res:
        assert res.status == 200
        
        data = await res.json()
        assert data is not None
        print(f"data : {data}")