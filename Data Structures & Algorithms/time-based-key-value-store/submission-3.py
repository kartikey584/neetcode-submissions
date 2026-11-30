class TimeMap:

    def __init__(self):
        self.data = defaultdict(list)
        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        self.data[key].append(value)
        self.time[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:

        if key in self.data.keys():
            left = 0
            right = len(self.time[key]) - 1
            result = ""
            while left <= right:

                mid = (left + right)//2

                if timestamp >= self.time[key][mid]:
                    result = self.data[key][mid]
                    left = mid + 1
                else:
                    right = mid - 1
            return result
        else:
            return ""

