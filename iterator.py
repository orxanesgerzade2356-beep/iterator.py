class SIter:
    def __init__(self, s):
        self.s=s
        self.p=0

    def __iter__(self):
        return self

    def __next__(self):
        if self.p==len(self.s):
            raise StopIteration
        c = self.s[self.p]
        self.p += 1
        return c


def sgen(s):
    for x in s:
        yield x


for i in SIter("hello"):
    print(i)

for o in sgen("world"):
    print(o)