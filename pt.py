from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, id, name, hp, atk):
        self.champion_id = id
        self.name = name
        self.base_hp = hp
        self.base_atk = atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        else:
            return False

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        else:
            return False

    def __lt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() < other.get_combat_power()
        else:
            return False

class Warrior(Champion):
    def __init__(self, id, name, hp, atk, shield_bonus):
        super().__init__(id, name, hp, atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus

class Mage(Champion):
    def __init__(self, id, name, hp, atk, ability_power):
        super().__init__(id, name, hp, atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.ability_power * self.base_atk

champion_pool = [
    Warrior('WAR01', 'Rikkei Knight', 1200, 300, 150),
    Warrior('WAR02', 'Steel Guardian', 1500, 250, 200),
    Mage('MAG01', 'Rikkei Wizard', 800, 500, 250)
]

def find_by_id(id):
    for i, champ in enumerate(champion_pool):
        if champ.champion_id == id:
            return i
    return -1

def display_pool():
    print('--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---')
    print('Mã     | Tên tướng            | Hệ       | HP    | ATK   | Chỉ số riêng      | Chiến lực')
    print('-----------------------------------------------------------------------------------------------------')
    for champ in champion_pool:
        print(f'{champ.champion_id:<6} | {champ.name:<20} | {('Warrior' if isinstance(champ, Warrior) else 'Mage'):<8} | {champ.base_hp:<5} | {champ.base_atk:<5} | {(f'Armor : {champ.shield_bonus}' if isinstance(champ, Warrior) else f'Mana: {champ.ability_power}'):<17} | {champ.get_combat_power()}')
    print('-----------------------------------------------------------------------------------------------------')

def make_champion():
    choice = input('''\nChọn lớp tướng bạn muốn:
1: Warrior
2: Mage
> Nhập lựa chọn: ''')
    match choice:
        case '1':
            print('--- TẠO TƯỚNG WARRIOR ---')
            new_id = input('Nhập mã tướng: ').strip().upper()
            if find_by_id(new_id) != -1:
                print('Mã đã tồn tại!')
                return
            new_name = input('Nhập tên tướng: ').strip().title()
            new_hp = int(input('Nhập HP: '))
            if new_hp <= 0:
                new_hp = 100
            new_atk = int(input('Nhập ATK: '))
            if new_atk <= 0:
                new_atk = 100
            new_armor = int(input('Nhập Armor: '))
            champion_pool.append(Warrior(new_id, new_name, new_hp, new_atk, new_armor))
            print(f'Thêm tướng Warrior thành công!\nMã: {new_id} | Tên: {new_name} | Chiến lực: {champion_pool[len(champion_pool)-1].get_combat_power()}')
        case '2':
            print('--- TẠO TƯỚNG MAGE ---')
            new_id = input('Nhập mã tướng: ').strip().upper()
            if find_by_id(new_id) != -1:
                print('Mã đã tồn tại!')
                return
            new_name = input('Nhập tên tướng: ').strip().title()
            new_hp = int(input('Nhập HP: '))
            if new_hp <= 0:
                new_hp = 100
            new_atk = int(input('Nhập ATK: '))
            if new_atk <= 0:
                new_atk = 100
            new_mana = int(input('Nhập Mana: '))
            champion_pool.append(Mage(new_id, new_name, new_hp, new_atk, new_mana))
            print(f'Thêm tướng Mage thành công!\nMã: {new_id} | Tên: {new_name} | Chiến lực: {champion_pool[len(champion_pool)-1].get_combat_power()}')

def compare_champion():
    print('--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---')
    first_champ = input('Nhập mã tướng thứ nhất: ').strip().upper()
    first_index = find_by_id(first_champ)
    if first_index == -1:
        print(f'Mã tướng {first_champ} không hợp lệ, bỏ qua!')
        return
    second_champ = input('Nhập mã tướng thứ nhất: ').strip().upper()
    second_index = find_by_id(second_champ)
    if second_index == -1:
        print(f'Mã tướng {second_champ} không hợp lệ, bỏ qua!')
        return
    if champion_pool[first_index] > champion_pool[second_index]:
        winner = champion_pool[first_index]
        losser = champion_pool[second_index]
    else:
        winner = champion_pool[second_index]
        losser = champion_pool[first_index]
    print(f'''Thông tin so sánh:
{first_champ:<5} - {champion_pool[first_index].name:<13} | Hệ: {('Warrior' if isinstance(champion_pool[first_index], Warrior) else 'Mage'):<7} | Chiến lực: {champion_pool[first_index].get_combat_power()}
{second_champ:<5} - {champion_pool[second_index].name:<13} | Hệ: {('Warrior' if isinstance(champion_pool[second_index], Warrior) else 'Mage'):<7} | Chiến lực: {champion_pool[second_index].get_combat_power()}
Kết quả: {winner.champion_id} - {winner.name} mạnh hơn {losser.champion_id} - {losser.name}''')

def total_combat_power():
    check = True
    total_power = 0
    print('--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---')
    team = input('Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ')
    list_champ = team.split(',')
    for champ in list_champ:
        if find_by_id(champ.strip().upper()) == -1:
            unvailable_champ = champ.strip().upper()
            check = False
            break
    if not check:
        print(f'Mã tướng {unvailable_champ} không hợp lệ, bỏ qua!')
        return
    print('Danh sách đội hình:')
    for i, champ in enumerate(list_champ):
        champ_index = find_by_id(champ.strip().upper())
        total_power += champion_pool[champ_index].get_combat_power()
        print(f'{i+1}. {champ.strip().upper()} - {champion_pool[champ_index].name} | Chiến lực: {champion_pool[champ_index].get_combat_power()}')
    print(f'Tổng chiến lực đội hình: {total_power}')

def main():
    while True:
        choice = input('''\n=== RIKKEI RPG - AUTO-BATTELER MANAGER ===
1: Hiển thị bể tướng hiện có
2: Thêm quân cờ mới
3: So sánh 2 quân cờ
4: Tính tổng chiến lực Đội Hình Ra Sân
5: Thoát chương trình
===============================================
Nhập lựa chọn (1-5): ''')
        print()
        match choice:
            case '1':
                display_pool()
            case '2':
                make_champion()
            case '3':
                compare_champion()
            case '4':
                total_combat_power()
            case '5':
                print('Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!')
                break

main()