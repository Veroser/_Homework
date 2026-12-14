from memory_manager import MemoryManager
from registry_emulator import RegistryEmulator


def test_memory():
    print("=== Тесты менеджера памяти ===")
    mm = MemoryManager(max_heap_size=100)

    p1 = mm.allocate(20)
    p2 = mm.allocate(30)
    print(f"После выделения 20+30: {mm.get_status()}")

    mm.free(p1)
    print(f"После free(p1): {mm.get_status()}")

    print(f"Утечки: {mm.find_leaks()} (ожидали [{p2}])")

    try:
        mm.allocate(100)
    except MemoryError as e:
        print(f"Ошибка памяти: {e}")


def test_registry():
    print("\n=== Тесты реестра ===")
    reg = RegistryEmulator()

    run_key = "Software\\Microsoft\\Windows\\CurrentVersion\\Run"
    reg.set_value("HKCU", run_key, "MyApp", "C:\\MyApp\\app.exe")

    val = reg.get_value("HKCU", run_key, "MyApp")
    print(f"Автозапуск: {val}")

    print(f"Содержимое HKCU: {reg.list_branch('HKCU')}")

    reg.delete_value("HKCU", run_key, "MyApp")
    print(f"После удаления: {reg.get_value('HKCU', run_key, 'MyApp')} (ожидали None)")


if __name__ == "__main__":
    test_memory()
    test_registry()
