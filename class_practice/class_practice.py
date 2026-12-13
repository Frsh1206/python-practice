#20261130
class Player: # 類別首字母要大寫
    def __init__(self, name):
        self.name = name
        self.bag = {}

    def add_item(self, item_name, count):
        if item_name in self.bag:
            self.bag[item_name] = self.bag[item_name] + count
        else:
            self.bag[item_name] = count
        print(f"已新增【{item_name}】 x {count} 個。")

    def show_bag(self):
        if self.bag: # if + 變數 = 直接判斷 True / False
            for item_name, count in self.bag.items():
                print(f"{item_name} x {count} 個")
        else:
            print("背包是空的。")

    def use_item(self, item_name, count):
        if item_name not in self.bag:
            print(f"背包沒有【{item_name}】。")
            return False
        if self.bag[item_name] < count:
            print(f"【{item_name}】數量不足。")
            return False
        self.bag[item_name] -= count
        if self.bag[item_name] == 0:
            del self.bag[item_name]
        print(f"已使用【{item_name}】 x {count} 個。")
        return True

p = Player("阿匹")
p2 = Player("牛牛")
p.add_item("生命藥水", 5)
p.add_item("魔力藥水", 5)
print(p.bag)
p.show_bag()
p2.show_bag()
p.use_item("生命藥水", 2)    # 成功，剩 3
p.use_item("生命藥水", 9)    # 數量不足
p.use_item("金鑰匙", 1)      # 沒有這個道具
p.use_item("生命藥水", 3)    # 成功，歸零被刪除
p.show_bag()                 # 只剩魔力藥水
