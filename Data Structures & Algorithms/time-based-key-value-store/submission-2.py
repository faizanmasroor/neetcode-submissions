class TimeMap:

    def __init__(self):
        self.store: dict[str, list[tuple[str, int]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        arr: list[tuple[str, int]] = self.store[key]
        index = -1
        low = 0
        high = len(arr) - 1
        while low <= high:
            mid = (low + high) // 2
            if arr[mid][1] == timestamp:
                index = mid
                break
            if arr[mid][1] < timestamp:
                low = mid + 1
            else:
                high = mid - 1
        if index != -1:
            return arr[index][0]
        if high == -1:
            return ""
        return arr[high][0]

