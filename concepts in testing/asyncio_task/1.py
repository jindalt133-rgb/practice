import aiohttp
import asyncio

async def fetch(url):
    await asyncio.sleep(1)
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            await asyncio.sleep(1.5)
            print(url, response.status)

async def main():
    urls= [
        "https://api.github.com",
        "http://httpbin.org/get"
    ]

    await asyncio.gather(*(fetch(url) for url in urls))

asyncio.run(main(), debug= True)