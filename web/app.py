from flask import Flask, render_template
import socket

app = Flask(__name__)

@app.route('/')
def home():
    # Liste de fruits et légumes avec images Unsplash
    products = [
        {
            "name": "Pommes Gala", 
            "price": 2.50, 
            "unit": "kg",
            "image": "https://images.unsplash.com/photo-1567306226416-28f0efdc88ce?w=400",
            "description": "Pommes rouges croquantes et naturellement sucrées."
        },
        {
            "name": "Carottes Bio", 
            "price": 1.80, 
            "unit": "botte",
            "image": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=400",
            "description": "Carottes fraîches avec fannes, cultivées sans pesticides."
        },
        {
            "name": "Bananes Cavandish", 
            "price": 1.99, 
            "unit": "kg",
            "image": "https://images.unsplash.com/photo-1603833665858-e61d17a86224?w=400",
            "description": "Bananes mûres à point, riches en potassium."
        },
        {
            "name": "Avocats Hass", 
            "price": 1.50, 
            "unit": "pièce",
            "image": "https://images.unsplash.com/photo-1523049673857-eb18f1d7b578?w=400",
            "description": "Avocats crémeux, parfaits pour vos toasts ou guacamole."
        },
{
            "name": "Fraises Gariguette", 
            "price": 4.50, 
            "unit": "barquette",
            "image": "https://cdn.pixabay.com/photo/2018/04/29/11/54/strawberries-3359755_640.jpg",
            "description": "Fraises parfumées et sucrées, idéales pour le dessert."
        },
        {
            "name": "Épinards Frais", 
            "price": 3.00, 
            "unit": "kg",
            "image": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=400",
            "description": "Grandes feuilles d'épinards tendres et riches en fer."
        }
    ]
    
    hostname = socket.gethostname()
    return render_template('index.html', hostname=hostname, products=products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)