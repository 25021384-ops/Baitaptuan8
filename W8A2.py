class Date:
    def __init__(self, d, m, y):
        self.d = d
        self.m = m
        self.y = y

    def is_leap(self):
        return self.y % 400 == 0 or (self.y % 4 == 0 and self.y % 100 != 0)

    def is_valid(self):
        if self.y <= 0 or self.m < 1 or self.m > 12 or self.d < 1:
            return False
        days = [0, 31, 29 if self.is_leap() else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        return self.d <= days[self.m]

    def get_next_date(self):
        days = [0, 31, 29 if self.is_leap() else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        nd, nm, ny = self.d + 1, self.m, self.y
        if nd > days[nm]:
            nd = 1
            nm += 1
            if nm > 12:
                nm = 1
                ny += 1
        return f"{nd:02d}/{nm:02d}/{ny:04d}"

if __name__ == '__main__':
    try:
        date_str = input().strip()
        d, m, y = map(int, date_str.split('/'))
        date_obj = Date(d, m, y)
        
        if date_obj.is_valid():
            print(date_obj.get_next_date())
        else:
            print("INVALID")
    except:
        print("INVALID")