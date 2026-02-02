class Hero:
    def __init__(self, name, job, hp, hero_type="hero"):
        self.name = name
        self.job = job
        self.hp = hp
        self.max_hp = hp
        self.type = hero_type  
        print(f"✨ {self.name} memasuki arena!")

    def is_alive(self):
        return self.hp > 0

    def attack(self, enemy, damage):
    
        if not self.is_alive():
            print(f" {self.name} sudah mati dan tidak bisa menyerang!")
            return

        if not enemy.is_alive():
            print(f" {enemy.name} sudah mati!")
            return

        
        if damage <= 0:
            print("❌ Damage harus lebih dari 0!")
            return

        
        if self.type == "boss" and self.hp <= self.max_hp / 2:
            print(" Raja Iblis memasuki RAGE MODE!")
            damage = damage * 2
            print(" Critical Hit!")

        print(f" {self.name} menyerang {enemy.name} sebesar {damage}")
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.hp -= damage

        if self.hp < 0:
            self.hp = 0

        print(f" {self.name} HP tersisa: {self.hp}")

        if self.hp == 0:
            print(f" {self.name} telah mati!")

    def heal(self):
        if not self.is_alive():
            print(f" {self.name} sudah mati dan tidak bisa heal!")
            return

        if self.job == "Healer":
            heal_amount = 40
        elif self.job == "Mage":
            heal_amount = 20
        else:
            heal_amount = 15

        self.hp += heal_amount

        if self.hp > self.max_hp:
            self.hp = self.max_hp

        print(f"💚 {self.name} heal {heal_amount} HP (sekarang {self.hp})")


# RANGKAIAN PERMAINAN

warrior = Hero("Alucard", "Warrior", 150)
mage = Hero("Merlin", "Mage", 100)
healer = Hero("Ariel", "Healer", 110)

goblin = Hero("Goblin", "Monster", 60, "normal")
boss = Hero("Raja Iblis", "Boss", 200, "boss")

print("\n=== PARTY MELAWAN GOBLIN ===")
warrior.attack(goblin, 30)
mage.attack(goblin, 40)
goblin.attack(warrior, 15)
warrior.attack(goblin, 50)

print("\n=== GOBLIN DIKALAHKAN ===")

print("\n=== PARTY MELAWAN RAJA IBLIS ===")
mage.attack(boss, 40)
warrior.attack(boss, 35)
boss.attack(warrior, 30)
healer.heal()

mage.attack(boss, 60)
warrior.attack(boss, 40)

print("\n=== RAJA IBLIS MENYERANG DALAM RAGE MODE ===")
boss.attack(mage, 50)

print("\n=== SERANGAN TERAKHIR ===")
warrior.attack(boss, 60)