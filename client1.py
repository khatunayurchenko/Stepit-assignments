# ==========================================
# Homework 24 - Smart Chat Server
# Lecture 24 - WebSockets
# Client - Real-time Communication
# ==========================================


# 1. საჭირო ბიბლიოთეკების შემოტანა
import websockets
import asyncio


# 2. სერვერიდან შეტყობინებების მიღების ფუნქცია
async def receive_message(websocket):

    # სერვერიდან შეტყობინებების მუდმივი მიღება
    async for message in websocket:

        # მიღებული შეტყობინების ტერმინალში გამოტანა
        print(message)


# 3. სერვერზე შეტყობინებების გაგზავნის ფუნქცია
async def send_message(websocket, username):

    # შეტყობინებების მუდმივი გაგზავნა
    while True:

        # მომხმარებლისგან ტექსტის მიღება
        message = await asyncio.to_thread(input, "Enter message: ")

        # ჩატიდან გასვლის ბრძანების შემოწმება
        if message == "exit":
            break

        # სპეციალური ბრძანებების გაგზავნა
        if message.startswith("/"):
            await websocket.send(message)

        # ჩვეულებრივი შეტყობინების სახელით გაგზავნა
        else:
            await websocket.send(f"[{username}]: {message}")


# 4. მთავარი ასინქრონული ფუნქციის შექმნა
async def main():

    # მომხმარებლის სახელის შეყვანა
    username = input("Enter your username: ")

    # WebSocket სერვერთან დაკავშირება
    async with websockets.connect("ws://localhost:8000") as websocket:

        # მომხმარებლის სახელის სერვერზე გაგზავნა
        await websocket.send(username)

        # წარმატებული დაკავშირების შეტყობინება
        print(f"Welcome to the chat, {username}!")


# 5. შეტყობინებების მიღების ფონური დავალების შექმნა
        receive_task = asyncio.create_task(receive_message(websocket))

        try:
            # შეტყობინებების გაგზავნის ფუნქციის გამოძახება
            await send_message(websocket, username)

        finally:
            # ფონური დავალების გაუქმება
            receive_task.cancel()

            # გაუქმებული დავალების უსაფრთხო დასრულება
            try:
                await receive_task

            except asyncio.CancelledError:
                pass

            # ჩატიდან გასვლის შეტყობინება
            print("You left the chat.")


# 6. მთავარი ასინქრონული პროგრამის გაშვება
if __name__ == "__main__":
    asyncio.run(main())