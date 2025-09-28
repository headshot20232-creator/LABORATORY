import time

class Student:
    def __init__(self, last, first, grade, classroom, bus, tlast, tfirst):
        self.last = last.strip()
        self.first = first.strip()
        self.grade = int(grade)
        self.classroom = int(classroom)
        self.bus = int(bus)
        self.tlast = tlast.strip()
        self.tfirst = tfirst.strip()

    def __str__(self):
        return f"{self.last}, {self.first}, Grade: {self.grade}, Classroom: {self.classroom}, Bus: {self.bus}, Teacher: {self.tlast} {self.tfirst}"


class SchoolSearch:
    def __init__(self, filename="students.txt"):
        self.filename = filename
        self.students = []
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split(",")
                        if len(parts) == 7:
                            s = Student(*parts)
                            self.students.append(s)
        except FileNotFoundError:
            print("Файл students.txt не найден. Поместите его в папку с программой.")
            exit(1)

    def search_student(self, lastname, bus=False):
        start = time.perf_counter()
        results = [s for s in self.students if s.last.upper() == lastname.upper()]
        end = time.perf_counter()
        for s in results:
            if bus:
                print(f"{s.last}, {s.first} -> Bus: {s.bus}")
            else:
                print(f"{s.last}, {s.first}, Grade: {s.grade}, Classroom: {s.classroom}, Teacher: {s.tlast} {s.tfirst}")
        print(f"Время поиска: {(end-start):.6f} сек")

    def search_teacher(self, lastname):
        start = time.perf_counter()
        results = [s for s in self.students if s.tlast.upper() == lastname.upper()]
        end = time.perf_counter()
        for s in results:
            print(f"{s.last}, {s.first}")
        print(f"Время поиска: {(end-start):.6f} сек")

    def search_classroom(self, number):
        start = time.perf_counter()
        results = [s for s in self.students if s.classroom == int(number)]
        end = time.perf_counter()
        for s in results:
            print(f"{s.last}, {s.first}")
        print(f"Время поиска: {(end-start):.6f} сек")

    def search_bus(self, number):
        start = time.perf_counter()
        results = [s for s in self.students if s.bus == int(number)]
        end = time.perf_counter()
        for s in results:
            print(f"{s.last}, {s.first}, Grade: {s.grade}, Classroom: {s.classroom}")
        print(f"Время поиска: {(end-start):.6f} сек")

    def delete_student(self, lastname):
        before = len(self.students)
        self.students = [s for s in self.students if s.last.upper() != lastname.upper()]
        after = len(self.students)
        print(f"Удалено записей: {before - after}")

    def update_student(self, lastname, field, new_value):
        updated = 0
        for s in self.students:
            if s.last.upper() == lastname.upper():
                if hasattr(s, field):
                    if field in ["grade", "classroom", "bus"]:
                        setattr(s, field, int(new_value))
                    else:
                        setattr(s, field, new_value.strip())
                    updated += 1
        print(f"Обновлено записей: {updated}")

    def run(self):
        print("SchoolSearch запущен. Введите команду (Q для выхода).")
        while True:
            cmd = input(">>> ").strip()
            if not cmd:
                continue
            if cmd.upper().startswith("Q"):
                print("Выход...")
                break
            elif cmd.upper().startswith("S"):
                parts = cmd.split()
                if len(parts) >= 2:
                    lastname = parts[1]
                    if len(parts) == 3 and parts[2].upper().startswith("B"):
                        self.search_student(lastname, bus=True)
                    else:
                        self.search_student(lastname)
            elif cmd.upper().startswith("T"):
                parts = cmd.split(":")
                if len(parts) == 2:
                    self.search_teacher(parts[1].strip())
            elif cmd.upper().startswith("C"):
                parts = cmd.split(":")
                if len(parts) == 2:
                    self.search_classroom(parts[1].strip())
            elif cmd.upper().startswith("B"):
                parts = cmd.split(":")
                if len(parts) == 2:
                    self.search_bus(parts[1].strip())
            elif cmd.upper().startswith("DEL"):
                # пример: DEL DROP
                parts = cmd.split()
                if len(parts) == 2:
                    self.delete_student(parts[1])
            elif cmd.upper().startswith("UPD"):
                # пример: UPD DROP grade 3
                parts = cmd.split()
                if len(parts) == 4:
                    self.update_student(parts[1], parts[2], parts[3])
            else:
                print("Неизвестная команда.")


if __name__ == "__main__":
    app = SchoolSearch()
    app.run()
