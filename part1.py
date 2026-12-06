# ==========================================
# Homework 23 - Restaurant Kitchen
# Lecture 23 - Async Programming
# Part 1 - Synchronous Programming
# ==========================================


# 1. დროის მოდულის შემოტანა
import time

# 2. კერძის მომზადების ფუნქციის შექმნა
def prepare(dish, seconds):

    # კერძის მომზადების დაწყება
    print("Start", dish)

    # კერძის მომზადებისთვის საჭირო დრო
    time.sleep(seconds)

    # კერძის მომზადების დასრულება
    print("Done", dish)


# 3. საწყისი დროის დაფიქსირება
start = time.time()

# 4. კერძების თანმიმდევრული მომზადება
prepare("soup", 3)
prepare("salad", 1)
prepare("pasta", 4)

# 5. საერთო დროის გამოთვლა და გამოტანა
print("Total:", round(time.time() - start), "seconds")