#==========================================
#საშინაო დავალება 16
#ონლაინ მაღაზიის პროდუქტების მართვის სისტემა
#==========================================

#ვქმნი Product კლასს
class Product:

    #1. კლასის ატრიბუტები (Class Attributes)

    #მაღაზიის დასახელება
    store_name = "TechShop Georgia"

    #მაღაზიის ვალუტა
    currency = "GEL"

    #შექმნილი პროდუქტების საერთო რაოდენობა
    total_products = 0

     #2. კონსტრუქტორი (__init__)

    #discount-ს აქვს საწყისი მნიშვნელობა 0
    def __init__(self, name, price, stock, category, discount=0):

        #პროდუქტის დასახელება
        self.name = name

        #პროდუქტის ფასი
        self.price = price

        #პროდუქტის რაოდენობა მარაგში
        self.stock = stock

        #პროდუქტის კატეგორია
        self.category = category

        #პროდუქტის მიმდინარე ფასდაკლება
        self.discount = discount

        #ყოველი ახალი ობიექტის შექმნისას
        #პროდუქტების საერთო რაოდენობას ვზრდი ერთით
        Product.total_products += 1

         #3. ინსტანსის მეთოდები (Instance Methods)

    #მეთოდი აბრუნებს პროდუქტის სრულ ინფორმაციას
    def get_info(self):

        #ვაბრუნებთ პროდუქტის ყველა მონაცემს
        return (
            f"Name: {self.name}\n"
            f"Price: {self.price} {Product.currency}\n"
            f"Stock: {self.stock}\n"
            f"Category: {self.category}\n"
            f"Discount: {self.discount}%"
        )


 #მეთოდი ცვლის პროდუქტის ფასდაკლებას
    def apply_discount(self, percent):

        #ახალ პროცენტს ვინახავ discount ატრიბუტში
        self.discount = percent

        #ვბეჭდავ შეტყობინებას
        print(
            f"{self.name}: ფასდაკლება შეიცვალა {percent}%-ით"
        )

#მეთოდი აახლებს პროდუქტის მარაგს
    def update_stock(self, amount):

        #ვითვლი მარაგის ახალ რაოდენობას
        new_stock = self.stock + amount

        #ვამოწმებ, ხომ არ იქნება მარაგი უარყოფითი
        if new_stock < 0:

            #ვბეჭდავ გაფრთხილებას
            print(f"გაფრთხილება: {self.name} - არასაკმარისი მარაგი!")

        else:

            #ვანახლებ პროდუქტის მარაგს
            self.stock = new_stock

            #ვბეჭდავ ახალ რაოდენობას
            print(f"{self.name}: მარაგი განახლდა - {self.stock}")

             #მეთოდი ითვლის საბოლოო ფასს ფასდაკლებით
    def calculate_final_price(self):

        #ფასდაკლების გამოთვლა
        discount_amount = self.price * self.discount / 100

        #საბოლოო ფასის გამოთვლა
        final_price = self.price - discount_amount

        #ვაბრუნებ საბოლოო ფასს
        return final_price

 #4. კლასის მეთოდი (Class Method)

    #კლასის მეთოდის დეკორატორი
    @classmethod

    #მეთოდი აბრუნებს შექმნილი პროდუქტების რაოდენობას
    def get_total_products_count(cls):

        #cls მიუთითებს კლასზე
        return cls.total_products

#==========================================
#5. ობიექტების შექმნა და ტესტირება
#==========================================

#ვქმნი პირველ პროდუქტს - სმარტფონი
p1 = Product("Smartphone X", 1200, 15, "Electronics")

#ვქმნი მეორე პროდუქტს - ყურსასმენები
#ამ პროდუქტს თავიდანვე აქვს 10% ფასდაკლება
p2 = Product("Wireless Headphones", 250, 30, "Electronics", discount=10)

#ვქმნი მესამე პროდუქტს - სპორტული ფეხსაცმელი
p3 = Product("Running Shoes", 180, 8, "Sportswear")


#==========================================
#მეთოდების შემოწმება
# ==========================================

#პირველი პროდუქტის სრული ინფორმაციის გამოტანა
print(p1.get_info())

#პირველ პროდუქტზე 15% ფასდაკლების გამოყენება
p1.apply_discount(15)

#საბოლოო ფასის გამოტანა
print(f"საბოლოო ფასი ფასდაკლებით: {p1.calculate_final_price()} {Product.currency}")


#მესამე პროდუქტის მარაგის გაზრდა 5-ით
p3.update_stock(5)

#მესამე პროდუქტის მარაგის შემცირება 2-ით
p3.update_stock(-2)


#კლასის მეთოდის გამოძახება
print(f"სულ შექმნილი პროდუქტები: {Product.get_total_products_count()}")


#==========================================
#მეთოდების გამოცდა - დამატებითი ტესტები
#==========================================

#მეორე პროდუქტის ინფორმაციის გამოტანა
print(p2.get_info())

#მეორე პროდუქტის საბოლოო ფასი 10% ფასდაკლებით
print(p2.calculate_final_price())  # 225.0

#ვცდილობ გავყიდოთ იმაზე მეტი, ვიდრე მარაგში გვაქვს
p3.update_stock(-100)

#მარაგი ისევ 11 უნდა დარჩეს
print(p3.stock)  # 11
