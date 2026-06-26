import asyncio
import time
from django.http import HttpResponse

async def timer_view(request):
    start = time.time()
    await asyncio.sleep(2)
    end = time.time()
    elapsed = round(end - start, 2)
    return HttpResponse(f"Contador de tempo: {elapsed} segundos")