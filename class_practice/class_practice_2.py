#2026/12/01
class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def take_damage(self, amount):
        self.hp = max(self.hp - amount, 0)
        print(f"{self.name} 受到 {amount} 點傷害。")
        if self.hp == 0:
            return False
        return True

p = Character("阿匹", 100)
o = Character("幽靈", 50)

while True:
    print(f"{p.name} 的血量 {p.hp}。\n{o.name} 的血量 {o.hp}。")
    if o.take_damage(20):
        if p.take_damage(15):
            print(f"{o.name} 剩餘血量：{o.hp}。")
            print(f"{p.name} 剩餘血量：{p.hp}。")
        else:
            print(f"{p.name}已死亡。\n戰鬥失敗。")
            break
    else:
        print(f"{o.name}已死亡。\n戰鬥勝利。")
        break