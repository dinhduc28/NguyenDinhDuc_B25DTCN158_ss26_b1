"""
Dòng print(f"Chiến binh {w1.name} xuất trận!") bị lỗi AttributeError vì trong lớp Warrior không gọi hàm khởi tạo của lớp cha Character, nên các thuộc tính name, hp, attack_power không được tạo.
Lập trình viên đã thiếu câu lệnh: super().__init__(name, hp, attack_power)
Nếu không dùng super(), có thể gọi trực tiếp: Character.__init__(self, name, hp, attack_power)
Sau khi sửa lỗi trên, chương trình sẽ gặp lỗi TypeError ở dòng if w1 > w2: vì Python không biết cách so sánh hai đối tượng Warrior.
Để dấu > hoạt động, cần nạp chồng toán tử bằng phương thức __gt__(self, other). Phương thức này nhận 2 tham số là self và other.
"""
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor
    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()
w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)
print(f"Chiến binh {w1.name} xuất trận!")
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")