#დავალება 13 - საშინაო დავალება
#ნაწილი 1 - საბანკო სიმულაციის სისტემა
#============================================

#wraps-ის იმპორტი დეკორატორისთვის
from functools import wraps


#1. გლობალური ცვლადები

#საბანკო სისტემა ჩართულია
SYSTEM_ACTIVE = True

#ცარიელი სია აუდიტის ჩანაწერებისთვის
GLOBAL_AUDIT_LOG = []

#2. დეკორატორი

#დეკორატორი იღებს ფუნქციას
def audit_system(func):

    #wraps ინარჩუნებს ფუნქციის სახელს და ინფორმაციას
    @wraps(func)

    #wrapper იღებს ნებისმიერი რაოდენობის არგუმენტს
    def wrapper(*args, **kwargs):

        #ვამოწმებ, ჩართულია თუ არა სისტემა
        if SYSTEM_ACTIVE == True:

            #ვამატებ ჩანაწერს გლობალურ სიაში
            GLOBAL_AUDIT_LOG.append(
                f"გამოძახებულია ფუნქცია: {func.__name__}"
            )

            #ვიძახებ თავდაპირველ ფუნქციას
            return func(*args, **kwargs)

        # თუ სისტემა გამორთულია
        else:
            print("საბანკო სისტემა გამორთულია")
            return None

    # ვაბრუნებ wrapper ფუნქციას
    return wrapper

#3. გარე ფუნქცია (Closure & Enclosing)

#ფუნქცია იღებს საწყის ბალანსს
def create_account_generator(initial_balance):

    #ანგარიშის საწყისი ბალანსი
    balance = initial_balance

    #ტრანზაქციის საწყისი ნომერი
    transaction_id = 0

    #დეკორატორი შიდა ფუნქციაზე
    @audit_system

    #შიდა გენერატორი იღებს ტრანზაქციის თანხას
    def transaction_generator(amount):

        #ვიყენებ გარე ფუნქციის ცვლადებს
        nonlocal balance, transaction_id

        #ვაახლებ ანგარიშის ბალანსს
        balance += amount

        #ტრანზაქციის ნომერს ვზრდი ერთით
        transaction_id += 1

        #გენერატორი აბრუნებს ახალ მდგომარეობას
        yield transaction_id, balance

    #ვაბრუნებ შიდა გენერატორ ფუნქციას
    return transaction_generator

#4. საბანკო სისტემის შემოწმება

#ვქმნი ანგარიშს 1000 ლარის ბალანსით
account = create_account_generator(1000)

#პირველი ტრანზაქცია - 200 ლარის დამატება
transaction1 = account(200)
print(next(transaction1))

#მეორე ტრანზაქცია - 100 ლარის გამოკლება
transaction2 = account(-100)
print(next(transaction2))

#მესამე ტრანზაქცია - 500 ლარის დამატება
transaction3 = account(500)
print(next(transaction3))

#აუდიტის ჩანაწერების გამოტანა
print(GLOBAL_AUDIT_LOG)
