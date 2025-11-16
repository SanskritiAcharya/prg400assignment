import asyncio
import time

# Coroutine 1: Print numbers 1 to 5 with 1 sec delay
async def print_numbers():
    for i in range(1, 6):
        print(f"Number: {i}")
        await asyncio.sleep(1)  # wait 1 second


# Coroutine 2: Print letters A to E with 1.5 sec delay
async def print_letters():
    for ch in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {ch}")
        await asyncio.sleep(1.5)  # wait 1.5 seconds


# Main coroutine
# Runs both tasks concurrently using asyncio.gather()
# Measures total execution time
async def main():
    start_time = time.time()  # record start time

    # Run both coroutines at the same time
    await asyncio.gather(
        print_numbers(),
        print_letters()
    )

    end_time = time.time()  # record end time
    total = end_time - start_time

    print(f"\nTotal time taken: {total:.2f} seconds")


# Execute the main coroutine
asyncio.run(main())
