# ==========================================
# Homework 24 - Smart Chat Server
# Lecture 24 - WebSockets
# Server - Real-time Communication
# ==========================================


# 1. საჭირო ბიბლიოთეკების შემოტანა
import websockets
import asyncio

# 2. დაკავშირებული მომხმარებლების შესანახი ლექსიკონი
clients = {}


# 3. შეტყობინების ყველა მომხმარებელთან გაგზავნა
async def broadcast(message, exclude=None):

    # ყველა დაკავშირებული მომხმარებლის გავლა
    for client in list(clients):

        # საჭიროების შემთხვევაში კონკრეტული კლიენტის გამოტოვება
        if client == exclude:
            continue

        try:
            # შეტყობინების გაგზავნა
            await client.send(message)

        except websockets.exceptions.ConnectionClosed:
            # გათიშული კლიენტის გამოტოვება
            continue


# 4. მომხმარებლის კავშირის მართვის ფუნქცია
async def handler(websocket):

    # მომხმარებლის სახელის საწყისი მნიშვნელობა
    username = None

    try:
        # მომხმარებლის სახელის მიღება
        username = await websocket.recv()

        # მომხმარებლისა და მისი კავშირის შენახვა
        clients[websocket] = username

        # სერვერის ტერმინალში ინფორმაციის გამოტანა
        print(f"{username} connected")

        # დანარჩენი მომხმარებლების ინფორმირება
        await broadcast(f"{username} joined the chat", exclude=websocket)


# 5. მომხმარებლისგან შეტყობინებების მუდმივი მიღება
        async for message in websocket:

            # მიღებული შეტყობინების გამოტანა სერვერზე
            print(f"{username}: {message}")

            # /echo ბრძანების დამუშავება
            if message.startswith("/echo "):
                text = message[6:]
                await websocket.send(text.upper())

            # /users ბრძანების დამუშავება
            elif message == "/users":
                online_users = ", ".join(clients.values())
                await websocket.send(f"Online users: {online_users}")

            # უცნობი ბრძანების დამუშავება
            elif message.startswith("/"):
                await websocket.send("Unknown command")

            # ჩვეულებრივი შეტყობინების ყველა კლიენტთან გაგზავნა
            else:
                await broadcast(message)

    # მოულოდნელი გათიშვის დამუშავება
    except websockets.exceptions.ConnectionClosed:
        pass

    finally:
        # მომხმარებლის კავშირის წაშლა ლექსიკონიდან
        if websocket in clients:
            del clients[websocket]

            # დანარჩენი მომხმარებლების ინფორმირება გასვლის შესახებ
            await broadcast(f"{username} left the chat")


# 6. სერვერის მთავარი ასინქრონული ფუნქციის შექმნა
async def main():

    # WebSocket სერვერის შექმნა და გაშვება
    async with websockets.serve(handler, "localhost", 8000):

        # სერვერის წარმატებით გაშვების შეტყობინება
        print("Smart Chat Server started")
        print("Server is listening on localhost:8000")

        # სერვერის მუდმივად მუშაობის უზრუნველყოფა
        await asyncio.Future()


# 7. სერვერის მთავარი ასინქრონული პროგრამის გაშვება
if __name__ == "__main__":
    asyncio.run(main())