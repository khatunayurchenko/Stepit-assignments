#==========================================
#საშინაო დავალება 17
#==========================================

#1. მშობელი კლასი (Parent Class)
class BankAccount:

    #კლასის ატრიბუტი - ბანკის დასახელება
    bank_name = "BOG"

    #კონსტრუქტორი იღებს ანგარიშის მონაცემებს
    def __init__(self, card_type, owner, balance):

        #ანგარიშის ბარათის ტიპი
        self.card_type = card_type

        #ანგარიშის მფლობელი
        self.owner = owner

        #საწყისი ბალანსი არ უნდა იყოს უარყოფითი
        if balance < 0:
            raise ValueError("საწყისი ბალანსი არ შეიძლება იყოს უარყოფითი")

        #კონფიდენციალური ბალანსი (Private)
        self.__balance = balance

    #Getter - ბალანსის წაკითხვა
    @property
    def balance(self):

        # ვაბრუნებთ კონფიდენციალურ ბალანსს
        return self.__balance

    #Setter - ბალანსის შეცვლა
    @balance.setter
    def balance(self, amount):

        #არ ვუშვებთ უარყოფით ბალანსს
        if amount >= 0:

            #ვანახლებთ ბალანსს
            self.__balance = amount

        else:

            #არასწორი ბალანსის შემთხვევაში შეცდომა
            raise ValueError("ბალანსი არ შეიძლება იყოს უარყოფითი")

    #Deleter - ბალანსის ჩანაწერის წაშლა
    @balance.deleter
    def balance(self):

        #ვბეჭდავ შეტყობინებას
        print("Balance record deleted.")

        #ვშლი კონფიდენციალურ ატრიბუტს
        del self.__balance

    #შიდა დამხმარე მეთოდი ბალანსის შესაცვლელად
    def _set_balance_internal(self, amount):

        #შიდა მეთოდი ცვლის კონფიდენციალურ ბალანსს
        self.__balance = amount

    #თანხის შეტანის მეთოდი
    def deposit(self, amount):

        #ვამოწმებ, არის თუ არა თანხა დადებითი
        if amount > 0:

            #თანხას ვამატებ მიმდინარე ბალანსს
            self.balance += amount

            #ვბეჭდავ განახლებულ ბალანსს
            print(f"შეტანილია {amount} GEL")
            print(f"ახალი ბალანსი: {self.balance} GEL")

        else:

            #არასწორი თანხის შემთხვევაში გაფრთხილება
            print("შესატანი თანხა უნდა იყოს დადებითი")

    #თანხის მოხსნის მეთოდი
    def withdraw(self, amount):

        #თანხა დადებითი უნდა იყოს
        if amount <= 0:
            print("მოსახსნელი თანხა უნდა იყოს დადებითი")

        #ვამოწმებ, გვაქვს თუ არა საკმარისი თანხა
        elif amount > self.balance:
            print("არასაკმარისი თანხა ანგარიშზე")

        else:

            #ვაკლებ თანხას ბალანსს
            self.balance -= amount

            #ვბეჭდავ ახალ ბალანსს
            print(f"მოხსნილია {amount} GEL")
            print(f"ახალი ბალანსი: {self.balance} GEL")

    #კლასის მეთოდი (Class Method)
    @classmethod
    def get_bank_name(cls):

        #cls მიუთითებს კლასზე
        return cls.bank_name

    #სტატიკური მეთოდი (Static Method)
    @staticmethod
    def calculate_tax(amount):

        #გადასახადის გამოთვლა - მაგალითი 18%
        tax = amount * 18 / 100

        #ვაბრუნებ გადასახადის თანხას
        return tax

#==========================================
#2. შვილი კლასი - SavingsAccount
#==========================================

#SavingsAccount მემკვიდრეობით იღებს BankAccount-ს
class SavingsAccount(BankAccount):

    #კონსტრუქტორი
    def __init__(self, card_type, owner, balance, interest_rate):

        #მშობელი კლასის კონსტრუქტორის გამოძახება
        super().__init__(card_type, owner, balance)

        #დამატებითი ატრიბუტი - საპროცენტო განაკვეთი
        self.interest_rate = interest_rate

    #პროცენტის დარიცხვის მეთოდი
    def apply_interest(self):

        #ვთვლი დასარიცხ პროცენტს
        interest = self.balance * self.interest_rate / 100

        # როცენტს ვამატებ ბალანსს
        self.deposit(interest)

        #ვბეჭდავ დარიცხულ პროცენტს
        print(f"დარიცხული პროცენტი: {interest:.2f} GEL")

    #მშობელი კლასის withdraw მეთოდის გადაფარვა
    def withdraw(self, amount):

        #ფიქსირებული საკომისიო
        fee = 10

        #ვამოწმებ თანხის სისწორეს
        if amount <= 0:
            print("მოსახსნელი თანხა უნდა იყოს დადებითი")

        #უნდა გვქონდეს თანხაც და საკომისიოც
        elif amount + fee > self.balance:
            print("არასაკმარისი თანხა საკომისიოს ჩათვლით")

        else:

            #მშობლის მეთოდით ვხსნი თანხას საკომისიოსთან ერთად
            super().withdraw(amount + fee)

            #ვბეჭდავ საკომისიოს
            print(f"მოხსნის საკომისიო: {fee} GEL")

#==========================================
#3. შვილი კლასი - CreditAccount
#==========================================

#CreditAccount მემკვიდრეობით იღებს BankAccount-ს
class CreditAccount(BankAccount):

    #კონსტრუქტორი იღებს საკრედიტო ლიმიტსაც
    def __init__(self, card_type, owner, balance, credit_limit):

        #მშობელი კლასის კონსტრუქტორის გამოძახება
        super().__init__(card_type, owner, balance)

        #დამატებითი ატრიბუტი - საკრედიტო ლიმიტი
        if credit_limit < 0:
            raise ValueError("საკრედიტო ლიმიტი არ შეიძლება იყოს უარყოფითი")

        self.credit_limit = credit_limit

    #საკრედიტო ანგარიშის Setter
    #ვიყენებ მშობელი კლასის balance property-ს
    @BankAccount.balance.setter
    def balance(self, amount):

        #ვამოწმებ საკრედიტო ლიმიტს
        if amount >= -self.credit_limit:

            #ლიმიტის ფარგლებში ვაახლებ ბალანსს
            self._set_balance_internal(amount)

        else:

            #ლიმიტის გადაჭარბების შემთხვევაში შეცდომა
            raise ValueError("საკრედიტო ლიმიტი გადაჭარბებულია")

    #თანხის მოხსნის მეთოდის გადაფარვა
    def withdraw(self, amount):

        #ვამოწმებ თანხის სისწორეს
        if amount <= 0:
            print("მოსახსნელი თანხა უნდა იყოს დადებითი")

        #ვამოწმებ საკრედიტო ლიმიტს
        elif self.balance - amount < -self.credit_limit:
            print("საკრედიტო ლიმიტი გადაჭარბებულია")

        else:

            #ვაახლებ ბალანსს
            self.balance -= amount

            #ვბეჭდავ შედეგს
            print(f"მოხსნილია {amount} GEL")
            print(f"ახალი ბალანსი: {self.balance} GEL")

#==========================================
#4. საბანკო სისტემის ტესტირება
#==========================================

#1. ჩვეულებრივი საბანკო ანგარიში
account1 = BankAccount("Visa", "Giorgi", 1000)

#ანგარიშზე 200 ლარის შეტანა
account1.deposit(200)

#ანგარიშიდან 300 ლარის მოხსნა
account1.withdraw(300)

#საბოლოო ბალანსის გამოტანა
print("ჩვეულებრივი ანგარიშის ბალანსი:", account1.balance)


#2. დანაზოგის ანგარიში
#ნგარიშის შექმნა 5%-იანი განაკვეთით
savings = SavingsAccount("Mastercard", "Nino", 1000, 5)

#პროცენტის დარიცხვა
savings.apply_interest()

#200 ლარის მოხსნა, 10 ლარის საკომისიოთი
savings.withdraw(200)

#საბოლოო ბალანსის გამოტანა
print("დანაზოგის ანგარიშის ბალანსი:", savings.balance)


#3. საკრედიტო ანგარიში
#ანგარიშის შექმნა 2000 ლარის ლიმიტით
credit = CreditAccount("Visa", "Luka", 500, 2000)

#თანხის მოხსნა
credit.withdraw(1000)

#კიდევ თანხის მოხსნა
credit.withdraw(1500)

#ლიმიტის გადაჭარბების მცდელობა
credit.withdraw(100)

#საბოლოო ბალანსის გამოტანა
print("საკრედიტო ანგარიშის ბალანსი:", credit.balance)


#4. კლასის და სტატიკური მეთოდების შემოწმება
#ბანკის სახელის გამოტანა
print("ბანკის სახელი:", BankAccount.get_bank_name())

#პირობითი გადასახადის გამოთვლა
print("გადასახადი:", BankAccount.calculate_tax(1000))

    





        


   
