class FileSystem:

    def __init__(self):
        self.fs = {}
        self.vals = {}

    def createPath(self, path: str, value: int) -> bool:
        segs = path.split("/")[1:]
        curr = self.fs
        for seg in segs[:-1]:
            if seg not in curr:
                return False
            curr = curr[seg]

        if segs[-1] in curr:
            return False
        curr[segs[-1]] = {}
        self.vals[path] = value
        return True      

    def get(self, path: str) -> int:
        if path not in self.vals:
            return -1
        return self.vals[path]


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.createPath(path,value)
# param_2 = obj.get(path)