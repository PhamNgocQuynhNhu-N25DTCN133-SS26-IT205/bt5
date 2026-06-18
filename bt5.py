from abc import ABC, abstractmethod

class Companion(ABC):

    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):

        if type(self) != type(other):
            raise TypeError('Chỉ có thể lai tạo 2 sinh vật cùng loài!')

        if isinstance(self, Dragon):

            return Dragon(
                name=f'{self.name} {other.name}',
                level=self.level + 1,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )

        elif isinstance(self, Pet):

            return Pet(
                name=f'{self.name} {other.name}',
                level=self.level + 1,
                bonus_atk=self.bonus_atk + other.bonus_atk
            )

        elif isinstance(self, Mount):

            return Mount(
                name=f'{self.name} {other.name}',
                level=self.level + 1,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )

        raise TypeError('Chỉ có thể lai tạo 2 sinh vật cùng loài!')


class Pet(Companion):

    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f'{self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!')


class Mount(Companion):

    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f'{self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!')


class Dragon(Pet, Mount):

    def __init__(self, name, bonus_atk, bonus_speed, level=1, **kwargs):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed,
            **kwargs
        )

    def unleash_skill(self):
        print(f'{self.name} thị uy:')
        print(f' - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!')
        print(f' - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!')


active_companions = []


def menu():
    print('''
===== COMPANION MANAGER =====
1. Xem đội hình sinh vật
2. Triệu hồi Pet
3. Triệu hồi Mount / Dragon
4. Lai tạo sinh vật
5. Xuất chiến
6. Thoát
''')

def show_team():

    if not active_companions:
        print('Đội hình hiện đang trống!')
        return

    for index, item in enumerate(active_companions, start=1):

        if isinstance(item, Dragon):
            print(
                f'{index}. [Dragon] {item.name} | '
                f'Cấp: {item.level} | '
                f'Atk: +{item.bonus_atk} | '
                f'Speed: +{item.bonus_speed}'
            )

        elif isinstance(item, Pet):
            print(
                f'{index}. [Pet] {item.name} | '
                f'Cấp: {item.level} | '
                f'Atk: +{item.bonus_atk}'
            )

        elif isinstance(item, Mount):
            print(
                f'{index}. [Mount] {item.name} | '
                f'Cấp: {item.level} | '
                f'Speed: +{item.bonus_speed}'
            )


def summon_pet():

    name = input('Nhập tên Pet: ').strip()

    try:
        bonus_atk = int(input('Nhập bonus_atk: '))
    except ValueError:
        print('Dữ liệu không hợp lệ!')
        return

    active_companions.append(
        Pet(name=name, bonus_atk=bonus_atk)
    )

    print('Triệu hồi thành công!')


def summon_mount_or_dragon():

    print('1. Mount')
    print('2. Dragon')

    choice = input('Lựa chọn: ').strip()

    if choice == '1':

        name = input('Nhập tên Mount: ').strip()

        try:
            bonus_speed = int(input('Nhập bonus_speed: '))
        except ValueError:
            print('Dữ liệu không hợp lệ!')
            return

        active_companions.append(
            Mount(
                name=name,
                bonus_speed=bonus_speed
            )
        )

    elif choice == '2':

        name = input('Nhập tên Dragon: ').strip()

        try:
            bonus_atk = int(input('Nhập bonus_atk: '))
            bonus_speed = int(input('Nhập bonus_speed: '))
        except ValueError:
            print('Dữ liệu không hợp lệ!')
            return

        active_companions.append(
            Dragon(
                name=name,
                bonus_atk=bonus_atk,
                bonus_speed=bonus_speed
            )
        )

    else:
        print('Lựa chọn không hợp lệ!')
        return

    print('Triệu hồi thành công!')


def breed():

    if len(active_companions) < 2:
        print('Không đủ sinh vật để lai tạo!')
        return

    show_team()

    try:
        first = int(input('Chọn sinh vật 1: '))
        second = int(input('Chọn sinh vật 2: '))
    except ValueError:
        print('Lựa chọn không hợp lệ!')
        return

    try:

        new_companion = (
            active_companions[first - 1]
            + active_companions[second - 1]
        )

        active_companions.append(new_companion)

        print('Lai tạo thành công!')
        print(
            f'Nhận được: {new_companion.name} '
            f'(Cấp {new_companion.level})'
        )

    except TypeError as e:
        print(e)


def battle():

    if not active_companions:
        print('Đội hình hiện đang trống!')
        return

    for item in active_companions:
        item.unleash_skill()


def main():
    while True:
        menu()

        try:
            choice = int(input('Lựa chọn của bạn: '))
        except ValueError:
            print('Lựa chọn phải là số!')
            continue

        match choice:

            case 1:
                show_team()

            case 2:
                summon_pet()

            case 3:
                summon_mount_or_dragon()

            case 4:
                breed()

            case 5:
                battle()

            case 6:
                print('Tạm biệt!')
                break

            case _:
                print('Lựa chọn không hợp lệ!')


if __name__ == '__main__':

    try:
        Companion('Test')
    except TypeError as e:
        print(e)

    main()