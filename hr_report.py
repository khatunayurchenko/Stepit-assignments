#საშინაო დავალება 15
#HR Report - თანამშრომლების ანალიზი
#==========================================

#საჭირო მოდულების იმპორტი
import csv
import json
import os
import time

from pathlib import Path
from datetime import datetime
from collections import Counter


#ვადგენ პროგრამის საქაღალდეს
BASE_DIR = Path(__file__).resolve().parent

#თანამშრომლების CSV ფაილის ბილიკი
DATA_FILE = BASE_DIR / "data" / "employees.csv"

#ანგარიშების საქაღალდის ბილიკი
OUTPUT_DIR = BASE_DIR / "output"


#==========================================
#ნაწილი 1.1 - ფაილის შემოწმება
#==========================================

def check_files():

    #ვქმნი output საქაღალდეს
    OUTPUT_DIR.mkdir(exist_ok=True)

    #ვამოწმებ employees.csv ფაილის არსებობას
    if not DATA_FILE.is_file():
        print("შეცდომა: data/employees.csv ვერ მოიძებნა")
        return False

    #ვბეჭდავ ფაილის სრულ ბილიკს
    print("ფაილი მოიძებნა:", DATA_FILE.resolve())

    return True

#==========================================
#ნაწილი 1.2 - სარეზერვო ასლის შექმნა
#==========================================

def backup_file(src, dst):

    #გადაკოპირებული ხაზების რაოდენობა
    line_count = 0

    #ერთ with-ში ვხსნი ორივე ფაილს
    with open(src, "r", encoding="utf-8", newline="") as source, \
         open(dst, "w", encoding="utf-8", newline="") as destination:

        #საწყისი ფაილის თითოეულ ხაზს ვკითხულობ
        for line in source:

            #ხაზს ვწერ ახალ ფაილში
            destination.write(line)

            #გადაკოპირებული ხაზების რაოდენობას ვზრდი
            line_count += 1

    #ვაბრუნებ ხაზების რაოდენობას
    return line_count

#==========================================
#ნაწილი 1.3 - ლოგების შენახვა
#==========================================

def log(message):

    #ვიღებ მიმდინარე დროს
    current_time = datetime.now().isoformat()

    #a რეჟიმი ახალ ჩანაწერს ამატებს
    with open(OUTPUT_DIR / "log.txt", "a", encoding="utf-8") as file:

        #დროისა და შეტყობინების ჩაწერა
        file.write(f"{current_time} - {message}\n")

#==========================================
#ნაწილი 1.4 - Lock ფაილი
#==========================================

def create_lock():

    try:
        #x რეჟიმი ქმნის მხოლოდ ახალ ფაილს
        with open(OUTPUT_DIR / "lock.txt", "x", encoding="utf-8") as file:

            #ფაილში ვწერ მიმდინარე დროს
            file.write(datetime.now().isoformat())

        print("Lock ფაილი შეიქმნა")

    #თუ ფაილი უკვე არსებობს
    except FileExistsError:

        print("ანგარიში უკვე შექმნილია")

#==========================================
#ნაწილი 2.1 - CSV ფაილის წაკითხვა
#==========================================

def read_csv():

    #ვხსნი თანამშრომლების ფაილს
    with open(DATA_FILE, "r", encoding="utf-8", newline="") as file:

        #ვქმნი CSV reader ობიექტს
        reader = csv.reader(file)

        #პირველი ხაზი არის სათაური
        header = next(reader)
        print("სათაური:", header)

        #თანამშრომლების რაოდენობა
        count = 0

        #გავივლი თანამშრომლებს
        for row in reader:

            count += 1

            #ვბეჭდავ მხოლოდ პირველ 3 თანამშრომელს
            if count <= 3:
                print(row)

        #ჩანაწერების რაოდენობა სათაურის გარეშე
        print("თანამშრომლების რაოდენობა:", count)

#=========================================
#ნაწილი 2.2 - თანამშრომლების ანალიზი
#==========================================

def analyze_employees():

    #ვქმნი სიას თანამშრომლებისთვის
    employees = []

    #ვკითხულობ CSV-ს DictReader-ით
    with open(DATA_FILE, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            #ხლფასს ტექსტიდან რიცხვად ვაქცეთ
            row["salary"] = int(row["salary"])

            #TRUE/FALSE-ს ვაქცევ Boolean-ად
            row["is_active"] = row["is_active"].strip().lower() == "true"

            employees.append(row)

    #თითოდეპარტამენტის თანამშრომლების რაოდენობა
    department_count = {}

    #თითო დეპარტამენტის ხელფასების ჯამი
    department_salary = {}

    #აქტიური თანამშრომლების სია
    active_employees = []

    for employee in employees:

        department = employee["department"]
        salary = employee["salary"]

        #თუ დეპარტამენტი ჯერ არ არის ლექსიკონში
        if department not in department_count:
            department_count[department] = 0
            department_salary[department] = 0

        #რაოდენობისა და ხელფასების ჯამის განახლება
        department_count[department] += 1
        department_salary[department] += salary

        #აქტიური თანამშრომლების გაფილტვრა
        if employee["is_active"]:
            active_employees.append(employee)

    #დეპარტამენტების სტატისტიკის სია
    stats = []

    for department in department_count:

        count = department_count[department]

        #საშუალო ხელფასის გამოთვლა
        average = department_salary[department] / count

        #სტატისტიკის დამატება სიაში
        stats.append({
            "department": department,
            "employee_count": count,
            "avg_salary": round(average, 2)
        })

    #TOP 3 აქტიური თანამშრომელი ხელფასით
    top_three = sorted(
        active_employees,
        key=lambda employee: employee["salary"],
        reverse=True
    )[:3]

    print("დეპარტამენტების სტატისტიკა:")

    for stat in stats:
        print(stat)

    print("TOP 3 აქტიური თანამშრომელი:")

    for employee in top_three:
        print(
            employee["first_name"],
            employee["last_name"],
            employee["salary"]
        )

    print("აქტიური:", len(active_employees))
    print("არააქტიური:", len(employees) - len(active_employees))

    #მონაცემებს ვაბრუნებ სხვა ფუნქციებისთვის
    return employees, stats

#==========================================
#ნაწილი 2.3 - department_stats.csv
#==========================================

def write_department_stats(stats):

    #სვეტების სახელები
    fields = ["department", "employee_count", "avg_salary"]

    #ვალაგებ საშუალო ხელფასის კლებადობით
    sorted_stats = sorted(
        stats,
        key=lambda item: item["avg_salary"],
        reverse=True
    )

    #ვქმნი CSV ფაილს
    with open(OUTPUT_DIR / "department_stats.csv", "w",
              encoding="utf-8", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        #ვწერ სათაურის ხაზს
        writer.writeheader()

        #ვწერ ყველა დეპარტამენტის მონაცემს
        writer.writerows(sorted_stats)

#===========================================
#ნაწილი 2.4 - high_earners.csv
#==========================================

def write_high_earners(employees):

    #ვქმნი მონაცემების სიას
    rows = []

    #პირველი ხაზი - სათაური
    rows.append(["id", "full_name", "department", "salary"])

    for employee in employees:

        #მხოლოდ აქტიური თანამშრომლები, >= 5000
        if employee["is_active"] and employee["salary"] >= 5000:

            #სახელისა და გვარის გაერთიანება
            full_name = employee["first_name"] + " " + employee["last_name"]

            #თანამშრომლის დამატება სიაში
            rows.append([
                employee["id"],
                full_name,
                employee["department"],
                employee["salary"]
            ])

    #შედეგების ჩაწერა CSV ფაილში
    with open(OUTPUT_DIR / "high_earners.csv", "w",
              encoding="utf-8", newline="") as file:

        writer = csv.writer(file)

        #ყველა ხაზის ერთდროულად ჩაწერა
        writer.writerows(rows)

    print("მაღალანაზღაურებადი აქტიური თანამშრომლები:", len(rows) - 1)

#=========================================
# ნაწილი 3.1 - ფაილის უსაფრთხო წაკითხვა
# ==========================================

def safe_read(path):

    try:
        #ვცდილობ ფაილის წაკითხვას
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    #თუ ფაილი არ არსებობს
    except FileNotFoundError:

        log(f"ფაილი ვერ მოიძებნა: {path}")
        return ""

    #თუ ფაილის ტექსტი დაზიანებულია
    except UnicodeDecodeError:

        log(f"კოდირების შეცდომა: {path}")

        #თავიდან ვხსნი და დაზიანებულ სიმბოლოებს ვცვლი
        with open(path, "r", encoding="utf-8", errors="replace") as file:
            return file.read()


#ტესტირების ცალკე ფუნქცია
def test_safe_read():

    #ვამოწმებ არარსებულ ფაილს
    print("Missing:", safe_read(OUTPUT_DIR / "missing.txt"))

    #ვქმნი სპეციალურად დაზიანებულ ფაილს
    with open(OUTPUT_DIR / "broken.txt", "wb") as file:
        file.write(bytes([99, 97, 102, 233, 32, 255]))

    #ვამოწმებ დაზიანებული ფაილის წაკითხვას
    print("Broken:", safe_read(OUTPUT_DIR / "broken.txt"))

#==========================================
#ნაწილი 3.2 - ქალაქების ანალიზი
#==========================================

def analyze_cities(employees):

    #ვიღებ თანამშრომლების ქალაქებს
    cities = []

    for employee in employees:
        cities.append(employee["city"])

    #ვითვლი თითოეული ქალაქის რაოდენობას
    city_counts = Counter(cities)

    #ვიღებ სამ ყველაზე ხშირ ქალაქს
    top_three = city_counts.most_common(3)

    #ვქმნი ტექსტურ ანგარიშს
    with open(OUTPUT_DIR / "cities.txt", "w", encoding="utf-8") as file:

        for city, count in top_three:

            #შედეგს ვბეჭდავ ტერმინალში
            print(city, count)

            #იმავე შედეგს ვწერ ფაილში
            print(city, count, file=file)

#==========================================
#ნაწილი 3.3 - JSON ფაილის შენახვა
#==========================================

def save_json_safe(data, path):

    #დროებითი ფაილის ბილიკი
    temp_path = Path(str(path) + ".tmp")

    #ჯერ ვწერ მონაცემებს დროებით ფაილში
    with open(temp_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False
        )

    #დროებითი ფაილით ვანაცვლებ მთავარ ფაილს
    os.replace(temp_path, path)

#=========================================
#ნაწილი 4.1 - საკუთარი Timer კლასი
#==========================================

class Timer:

    #კონსტრუქტორი იღებს ტაიმერის სახელს
    def __init__(self, name):
        self.name = name

    #with ბლოკში შესვლისას სრულდება
    def __enter__(self):

        print(f"START {self.name}")

        #ვინახავ დაწყების დროს
        self.start_time = time.perf_counter()

        #vაბრუნებ საკუთარ ობიექტს
        return self

    #with ბლოკიდან გამოსვლისას სრულდება
    def __exit__(self, exc_type, exc_value, traceback):

        #გასული დროის გამოთვლა
        elapsed = time.perf_counter() - self.start_time

        #ვამოწმებ მოხდა თუ არა შეცდომა
        if exc_type is not None:

            print(f"FAILED {self.name}: {exc_type.__name__}")

        else:
            print(f"FINISH {self.name}: {elapsed:.4f} seconds")

        #შეცდომა არ უნდა დაიმალოს
        return False

#==========================================
#ნაწილი 4.2 - Timer-ის შემოწმება
#==========================================

def test_timer():

    try:

        #ვიწყებთ ტაიმერს
        with Timer("test"):

            #განზრახ ვიწვევთ შეცდომას
            1 / 0

    #შეცდომას ვიჭერთ with ბლოკის გარეთ
    except ZeroDivisionError:

        print("ნულზე გაყოფის შეცდომა დამუშავებულია")


#==========================================
#მთავარი ფუნქცია - main()
#==========================================

def main():

    #ნაწილი 1 - ფაილები და ლოგირება

    #ვამოწმებ საწყისი ფაილის არსებობას
    if not check_files():
        return

    #პროგრამის დაწყების ლოგი
    log("პროგრამა დაიწყო")

    #ვქმნი სარეზერვო ასლს
    backup_path = OUTPUT_DIR / "employees_backup.csv"
    lines = backup_file(DATA_FILE, backup_path)

    print("გადაკოპირებული ხაზები:", lines)

    #ვქმნი Lock ფაილს
    create_lock()

    log("ნაწილი 1 დასრულდა")


    #ნაწილი 2 - CSV ანალიზი

    #ვზომავ CSV ანალიზის დროს
    with Timer("CSV ანალიზი"):

        #ვკითხულობ CSV ფაილს
        read_csv()

        #ვაანალიზებ თანამშრომლებს
        employees, stats = analyze_employees()

        #ვქმნი დეპარტამენტების სტატისტიკას
        write_department_stats(stats)

        #ვქმნი მაღალანაზღაურებადების ფაილს
        write_high_earners(employees)

    log("ნაწილი 2 დასრულდა")


    #ნაწილი 3 - შეცდომები და ანგარიშები

    #ვამოწმებ safe_read ფუნქციას
    test_safe_read()

    #ვადგენ ქალაქების TOP 3-ს
    analyze_cities(employees)

    #ვინახავ დეპარტამენტების სტატისტიკას JSON-ში
    save_json_safe(
        stats,
        OUTPUT_DIR / "summary.json"
    )

    log("ნაწილი 3 დასრულდა")


    #ნაწილი 4 - კონტექსტ-მენეჯერის ტესტი

    test_timer()

    log("ნაწილი 4 დასრულდა")

    #ნაწილი 5 - თეორიული პასუხები ქვემოთ კომენტარებში
    log("ნაწილი 5 დასრულდა")

    #პროგრამის დასრულების ლოგი
    log("პროგრამა დასრულდა")

    print("HR ანგარიში წარმატებით დასრულდა")


#პროგრამის მთავარი ფუნქციის გაშვება
if __name__ == "__main__":
    main()




# ==========================================
# ნაწილი 5 - თეორიული კითხვები
# ==========================================

# 1. რატომ ითვლება რეჟიმი w სახიფათოდ და რომელ რეჟიმს გამოიყენებდით,
# რომ არსებული ფაილი არ წაიშალოს?
# w რეჟიმი სახიფათოა, რადგან არსებული ფაილის გახსნისას
# მის ძველ შიგთავსს შლის და თავიდან იწყებს ჩაწერას.
# ძველი მონაცემების შესანარჩუნებლად გამოვიყენებდი a რეჟიმს,
# ხოლო ფაილის შემთხვევითი გადაწერის თავიდან ასაცილებლად x-ს.


# 2. რას აკეთებს __exit__() და რატომ აჯობებს with ხელით close()-ს?
# __exit__() ავტომატურად სრულდება with ბლოკის დასრულებისას,
# შეცდომის შემთხვევაშიც კი. with უკეთესია ხელით close()-ის გამოყენებაზე, 
# რადგან რესურსის სწორად დახურვაზე თვითონ ზრუნავს.


# 3. რატომ არ უნდა დავამუშაოთ CSV split(',')-ით? მოიყვანეთ მაგალითი.
# CSV ფაილში მძიმე შეიძლება თვითონ უჯრის ტექსტშიც გვხვდებოდეს.
# მაგალითად "Tbilisi, Georgia" ერთი მნიშვნელობაა, მაგრამ
# split(',') მას შეცდომით ორ ნაწილად გაყოფს.
# ამიტომ უნდა გამოვიყენოთ csv.reader ან csv.DictReader.