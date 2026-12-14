import asyncio
import random
import time
from concurrent.futures import ThreadPoolExecutor

ARRAYS_COUNT = 20
SIZES = (1000, 10000, 100000)
RESULTS_FILE = "results.txt"


def generate_arrays():
    return [
        [random.randint(1, 1000) for _ in range(SIZES[i % len(SIZES)])]
        for i in range(ARRAYS_COUNT)
    ]


def sum_sequential(arrays):
    return [sum(array) for array in arrays]


def sum_threads(arrays):
    with ThreadPoolExecutor(max_workers=len(arrays)) as executor:
        return list(executor.map(sum, arrays))


async def sum_async(arrays):
    return await asyncio.gather(*(asyncio.to_thread(sum, array) for array in arrays))


def measure(function, arrays):
    start = time.perf_counter()
    sums = function(arrays)
    return sums, time.perf_counter() - start


async def measure_async(arrays):
    start = time.perf_counter()
    sums = await sum_async(arrays)
    return sums, time.perf_counter() - start


def main():
    arrays = generate_arrays()

    sequential_sums, sequential_time = measure(sum_sequential, arrays)
    thread_sums, thread_time = measure(sum_threads, arrays)
    async_sums, async_time = asyncio.run(measure_async(arrays))

    lines = []
    lines.append("Суммы элементов массивов:")
    for index, (array, sequential, threaded, asynchronous) in enumerate(
        zip(arrays, sequential_sums, thread_sums, async_sums), start=1
    ):
        lines.append(
            f"Массив {index} ({len(array)} элементов): "
            f"последовательно={sequential}, потоки={threaded}, асинхронно={asynchronous}"
        )

    lines.append("Время выполнения:")
    lines.append(f"Последовательно: {sequential_time:.6f} с")
    lines.append(f"Потоки: {thread_time:.6f} с")
    lines.append(f"Асинхронно: {async_time:.6f} с")

    lines.append("Сравнительная таблица:")
    lines.append(f"{'Способ':<20}{'Время, с':>12}")
    lines.append(f"{'Последовательно':<20}{sequential_time:>12.6f}")
    lines.append(f"{'Потоки':<20}{thread_time:>12.6f}")
    lines.append(f"{'Асинхронно':<20}{async_time:>12.6f}")

    if sequential_sums == thread_sums == async_sums:
        lines.append("Проверка: суммы совпадают")
    else:
        lines.append("Проверка: суммы не совпадают")

    text = "\n".join(lines)
    print(text)

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        file.write(text + "\n")


if __name__ == "__main__":
    main()
