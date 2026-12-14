class RegistryEmulator:
    def __init__(self):
        self.registry = {
            "HKCU": {},
            "HKLM": {}
        }

    def set_value(self, branch, key_path, value_name, value):
        if branch not in self.registry:
            raise ValueError("Неизвестная ветка реестра (только HKCU или HKLM)")
        key = self.registry[branch].setdefault(key_path, {})
        key[value_name] = value

    def get_value(self, branch, key_path, value_name):
        key = self.registry.get(branch, {}).get(key_path)
        if key is None:
            return None
        return key.get(value_name)

    def delete_value(self, branch, key_path, value_name):
        key = self.registry.get(branch, {}).get(key_path)
        if key is None or value_name not in key:
            return False
        del key[value_name]
        return True

    def delete_key(self, branch, key_path):
        if key_path not in self.registry.get(branch, {}):
            return False
        del self.registry[branch][key_path]
        return True

    def list_branch(self, branch):
        if branch not in self.registry:
            raise ValueError("Неизвестная ветка")
        return self.registry[branch]
