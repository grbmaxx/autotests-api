
import asyncio

from websockets.asyncio.server import serve


async def handle_message(websocket):
    async for message in websocket:
        print(f"Получено сообщение от пользователя: {message}")

        for i in range(1, 6):
            response = f"{i} Сообщение пользователя: {message}"

            await websocket.send(response)


async def main():
    async with serve(handle_message, "localhost", 8765) as server:
        print("WebSocket запущен на ws://localhost:8765")

        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())