import asyncio
import aiohttp

async def fetch_with_retry(session, url, retries=3):
    for attempt in range(retries):
        try:
            async with session.get(url,timeout= 5) as response:
                response.raise_for_status()
                return await response.json()
        except Exception as e:
            if retries == attempt-1:
                raise
            await asyncio.sleep(1)

async def main():
    async with aiohttp.ClientSession() as session:
        data= await fetch_with_retry(session, "https://httpbin.org/get")
        print(data)

asyncio.run(main())

                        