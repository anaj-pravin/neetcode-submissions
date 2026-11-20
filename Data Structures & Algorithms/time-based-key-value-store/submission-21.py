class TimeMap:

    def __init__(self):
        self.h_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.h_map:
            self.h_map[key] = []
        self.h_map[key].append([value, timestamp])
        # print(self.h_map)

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        val = self.h_map.get(key, [])
        # print(f"get")
        # print(val)
        l, r = 0, len(val) - 1
        
        while l <= r:
            mid = (l + r) // 2
            # print(f"left = {l}, right = {r}, mid = {mid}")
            if l == r:
                # print("l == r")
                if val[mid][1] <= timestamp:
                    return val[mid][0]
                elif val[mid-1][1] <= timestamp:
                    return val[mid-1][0]
                return ""

            if val[mid][1] == timestamp:
                return val[mid][0]

            if val[mid][1] > timestamp:
                # print("time less")
                r = mid - 1
            elif val[mid][1] <= timestamp:
                # print("time more")
                if val[mid + 1][1] > timestamp:
                    return val[mid][0]
                # if (mid + 1) > r:
                #     return val[mid][0]
                # else:
                l = mid + 1

        return res




