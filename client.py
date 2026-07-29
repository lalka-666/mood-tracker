import asyncio

import httpx


async def user_input():
    return await asyncio.to_thread(input)


async def create_entry(mood, note):
    new_entry = {
        "mood": mood,
        "note": note
    }
    async with httpx.AsyncClient() as client: 
        response = await client.post(
            "http://127.0.0.1:8000/entries", 
            json=new_entry
        )
        if response.is_success:
            data = response.json()
            print(data)
        else:
            print(f"Error: {response.status_code} - {response.text}")


async def get_entries(date: str | None = None):
    if date:
        url = f"http://127.0.0.1:8000/entries?date={date}"
    else:
        url = "http://127.0.0.1:8000/entries"
        
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
        for i in data:
            print(i, end="\n")


async def delete_entry(id: int):
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"http://127.0.0.1:8000/entries/{id}")
        data = response.json()
        print(data)


async def main():
    print("Mood tracker is ready.")
    while True:
        print("Choose an action:")
        print("1 - Record current mood")
        print("2 - Show entries for a specific day")
        print("3 - Show all previous entries")
        print("4 - Delete an entry")
        print("5 - Close the application")
        choice = await user_input()
        
        if choice == "1": 
            print("Rate your mood from 1 to 10: ")
            mood = await user_input()
            print("Leave a note: ")
            note = await user_input()
            await create_entry(mood, note)
            print("Note created\n")
        elif choice == "2": 
            print("Enter date: ")
            date = await user_input()
            await get_entries(date)
        elif choice == "3":
            await get_entries()
        elif choice == "4":
            print("Enter entry id: ")
            id = int(await user_input())
            await delete_entry(id)
        elif choice == "5":
            break
        else:
            print("Invalid input. Exiting...")
            break


if __name__ == "__main__":
    asyncio.run(main())