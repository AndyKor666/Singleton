class Singleton:
    _instance=None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance=Singleton()
        return cls._instance
s1=Singleton().get_instance()
s2=Singleton().get_instance()

print("--- SINGLETON ---")
print("-----------------")
print(">>", s1 is s2)
print("-----------------")
print(">>", s1 is not s2)
print("-----------------")
