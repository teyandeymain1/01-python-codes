import sys


def main(lines):
  cleaned_lines = [line.strip() for line in lines if line.strip()]
  if not cleaned_lines:
    return

  step = int(cleaned_lines[0])

  if step == 1:
    m = int(cleaned_lines[1])
    menu_lines = cleaned_lines[2:]

    menu_info = [
        tuple(map(int, line.split())) for line in menu_lines[:m]
    ]
    order_info = [
        tuple(map(int, line.split()[1:])) for line in menu_lines[m:]
    ]
    step_1(menu_info, order_info)

  elif step == 2:
    second_line = cleaned_lines[1].split()
    m = int(second_line[0])
    k = int(second_line[1])

    log_lines = cleaned_lines[2 + m :]

    events = [
        (-1, int(line.split()[1]))
        if line.startswith("complete")
        else (int(line.split()[-2]), int(line.split()[-1]))
        for line in log_lines
        if line.strip()
    ]
    step_2(k, events)

  elif step == 3:
    second_line = cleaned_lines[1].split()
    m = int(second_line[0])

    log_lines = cleaned_lines[2 + m :]

    events = [
        (-1, int(line.split()[1]))
        if line.startswith("complete")
        else (int(line.split()[-2]), int(line.split()[-1]))
        for line in log_lines
        if line.strip()
    ]
    step_3(events)

  elif step == 4:
    second_line = cleaned_lines[1].split()
    m = int(second_line[0])

    menu_lines = cleaned_lines[2:]

    menu_info = {
      int(line.split()[1]): int(line.split()[2]) 
      for line in menu_lines[:m]
    }

    log_lines = cleaned_lines[2 + m :]

    events = []
    for line in log_lines:
      if line.startswith("check"):
        events.append((-1, -1, int(line.split()[1])))
      elif line.startswith("ready"):
        events.append((-2, int(line.split()[-2]), int(line.split()[-1])))
      else:
        events.append((-3, int(line.split()[-2]), int(line.split()[-1])))
    step_4(menu_info,events)

def step_1(menu_info, order_info):
  stocks = {menu: stock for (menu, stock, _) in menu_info}

  for seat, menu, quantity in order_info:
    current_stock = stocks.get(menu, 0)
    if quantity > current_stock:
      print(f"sold out {seat}")
    else:
      for _ in range(quantity):
        stocks[menu] -= 1
        print(f"received order {seat} {menu}")


def step_2(k, events):
  using_oven = 0
  cooking_menu = []
  waiting_menu = []

  for event in events:
    if event[0] == -1:
      if event[1] in cooking_menu:
        cooking_menu.remove(event[1])
        if waiting_menu:
          menu = waiting_menu.pop(0)
          print("ok", menu)
          cooking_menu.append(menu)
        else:
          print("ok")
          using_oven -= 1
      else:
        print("unexpected input")
    else:
      if using_oven >= k:
        print("wait")
        waiting_menu.append(event[1])
      else:
        print(event[1])
        cooking_menu.append(event[1])
        using_oven += 1

def step_3(events):
  orders = []
  for event in events:
    if event[0] == -1:
      for i, order in enumerate(orders):
        if order[1] == event[1]:
          removed_order = orders.pop(i)
          print("ready", removed_order[0], removed_order[1])
          break
        else:
          pass
    else:
      orders.append((event[0],event[1]))


def step_4(menu_info,events):
  waiting_menu = []
  amount = 0
  for event in events:
    if event[0] == -1:
      if waiting_menu:
        print("please wait")
      else:
        print(amount)
    elif event[0] == -2:
      waiting_menu.remove(event[2])
    else:
      waiting_menu.append(event[2])
      amount += menu_info[event[2]]

if __name__ == "__main__":
  input_lines = sys.stdin.read().splitlines()
  main(input_lines)