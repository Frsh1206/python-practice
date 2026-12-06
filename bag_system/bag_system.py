import json
import os

# 讀檔。
if os.path.exists("save.json"):
  with open("save.json", "r", encoding="utf-8") as player_data:
    player = json.load(player_data)
    print(f"歡迎回來，{player['name']}。")
else:
  player = {"name":"", "bag":{}}
  player["name"] = input("請輸入暱稱：")
  print(f"歡迎{player['name']}。")

# def 輸入數量，try except 輸入非整數時不報錯。
def enter_count(message):
  while True: # 不使用 while True 的話，except 後會直接結束輸入。
    try:
      count = int(input(message))
      if count > 0:
        return count
      print("請輸入大於 0 的整數。")
    except ValueError:
      print("請輸入整數。")

# def 新增道具。
def add_item(player, item_name, count):
  if item_name in player["bag"]:
    player["bag"][item_name] = player["bag"][item_name] + count
  else:
    player["bag"][item_name] = count
  print(f"已新增【{item_name}】{count}個。")

# def 使用道具。
def use_item(player, item_name, count):
  if item_name not in player["bag"]:
    print(f"背包內沒有【{item_name}】。")
    return False
  if player["bag"][item_name] < count:
    print(f"【{item_name}】數量不足。")
    return False
  player["bag"][item_name] = player["bag"][item_name] - count # remove 是 list 的功能，dict 不能用，需直接對於該標籤做減法。
  print(f"已使用【{item_name}】{count}個。")
  if player["bag"][item_name] == 0:
    del player["bag"][item_name]
  return True

# def 查看背包。
def see_item(player):
  if player["bag"]:
    for item_name, count in player["bag"].items():
      print(f"{item_name} x{count}")
  else:
    print(f"背包是空的。")

# def 存檔。
def save_data(player):
  with open("save.json", "w", encoding="utf-8") as player_data:
    json.dump(player, player_data, ensure_ascii=False)

# while True: 永遠成立條件，遇上 break 才會停止執行。
while True:
  # input 拿回的是字串，要用 int 轉為整數，若使用 input 則以下須改為 num == "1" 而非 num == 1。
  num = input("1 新增道具\n2 使用道具\n3 查看背包\n4 關閉\n請輸入數字：")

  # 如果全部使用 if 判定，會全部把條件都判定一次，但如果使用 if elif 判定，當檢查到某個 elif 條件成立時，將不會在往下判定。
  if num == "1":
    item_num = input("請輸入新增的道具：\n1 【生命藥水】\n2 【魔力藥水】\n3 【金鑰匙】\n4 返回\n")
    if item_num == "1":
      count = enter_count("請輸入數量：")
      add_item(player, "生命藥水", count)
      save_data(player)
    elif item_num == "2":
      count = enter_count("請輸入數量：")
      add_item(player, "魔力藥水", count)
      save_data(player)
    elif item_num == "3":
      count = enter_count("請輸入數量：")
      add_item(player, "金鑰匙", count)
      save_data(player)
    elif item_num == "4":
      pass

  elif num == "2":
    useitem_num = input("請輸入使用的道具：\n1 【生命藥水】\n2 【魔力藥水】\n4 返回\n")
    if useitem_num == "1":
      count = enter_count("請輸入數量：")
      use_item(player, "生命藥水",count)
      save_data(player)
    elif useitem_num == "2":
      count = enter_count("請輸入數量：")
      use_item(player, "魔力藥水",count)
      save_data(player)

  elif num == "3":
    see_item(player)
  elif num == "4":
    # 存檔。
    save_data(player)
    break