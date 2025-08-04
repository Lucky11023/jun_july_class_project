catogrie=["clothes","cosmetic","sports","electronics"]
for item in catogrie:
    print(item)
user_choice=input("please choose the catogrie of the product:")


clothes={
    "male": {
        " Shirt": {"price": 1200, "stock": 20, "size": "XL"},
        " T-Shirt": {"price": 800, "stock": 30, "size": "L"},
        " jeans": {"price": 2000, "stock": 15, "size": "32"},
        " Jacket": {"price": 3500, "stock": 10, "size": "XL"},
        " Kurta": {"price": 1500, "stock": 18, "size": "L"},
        " Blazer": {"price": 4500, "stock": 8, "size": "XL"}
},
    "female": {
        " Top": {"price": 1000, "stock": 25, "size": "M"},
        " Saree": {"price": 2500, "stock": 12, "size": "Free"},
        " Kurti": {"price": 1200, "stock": 20, "size": "L"},
        " Leggings": {"price": 700, "stock": 40, "size": "M"},
        " Gown": {"price": 3000, "stock": 6, "size": "XL"},
        " Salwar Suit": {"price": 1800, "stock": 15, "size": "L"}
}
}


cosmetic={
            "Lipstick":  {"price": 500, "stock": 10, "colour": "Red, Pink, Dark Brown"},
            "Foundation": {"price": 1200, "stock": 8, "shade": "Light, Medium, Dark"},
            "Mascara": {"price": 800, "stock": 12, "type": "Waterproof"},
            "Eye Shadow": {"price": 700, "stock": 15, "colour": "Nude, Smokey, Glitter"},
            "Blush": {"price": 600, "stock": 9, "shade": "Peach, Rose, Coral"},
            "Concealer": {"price": 750, "stock": 10, "shade": "Fair, Beige, Tan"},
            "Setting Spray": {"price": 900, "stock": 7, "type": "Matte Finish"},
            "Eyeliner": {"price": 650, "stock": 20, "colour": "Black, Brown, Blue"},
            "Face Cream": {"price": 1500, "stock": 6, "type": "Anti-aging"},
            "Moisturizer": {"price": 1100, "stock": 10, "type": "Hydrating"},
            "Shampoo": {"price": 400, "stock": 25, "type": "Anti-dandruff"},
            "Conditioner": {"price": 450, "stock": 22, "type": "Smooth & Silky"},
            "Hair Serum": {"price": 800, "stock": 14, "type": "Frizz Control"},
            "Face Wash": {"price": 350, "stock": 18, "type": "Oil Control"},
            "Sunscreen": {"price": 950, "stock": 10, "SPF": "SPF 50"},
            "Nail Polish": {"price": 250, "stock": 30, "colour": "Red, Nude, Glitter"},
            "Perfume": {"price": 2500, "stock": 5, "scent": "Floral, Woody, Fresh"},
            "Body Lotion": {"price": 600, "stock": 12, "type": "Cocoa Butter"},
            "Deodorant": {"price": 350, "stock": 16, "type": "Roll-on"},
            "Makeup Remover": {"price": 500, "stock": 10, "type": "Micellar Water"}
    }
    
def item_list():

    if user_choice.lower() == "clothes":    
        for gender, clothes_item in clothes.items():
            print(f"{gender}\n..................................")
            for item_name, product_detail in clothes_item.items():
                print(item_name)
                for product_detail, detail in product_detail.items():
                    print(f"    {product_detail} {detail}")

    elif user_choice.lower()=="cosmetic":    
        for cosmetic_item , prices in cosmetic.items():
            print(f"{cosmetic_item}")
            for prices, detail in prices.items():
                print(f"   -{prices}{detail}")


def buy_item(user_choice):
   product_name=input("enter the name of the product:")
   product_quantity=int(input("enter the quantity the product:"))

   if product_name.lower() in clothes:
       clothe_item=clothes[product_name]
       if clothe_item["stock"]>=product_quantity:
           price=clothe_item["price"]*product_quantity
           print("total price is Rs.",price)
       else:
            print("sorry the product is not avialiable at the moment")
   else:
        print("product not found")

   for product_name in catogrie:
    item_list(user_choice)
    buy_item(user_choice)
    break  
   
buy_item(user_choice)