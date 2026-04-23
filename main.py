from flask import Flask, render_template

app = Flask(__name__)

# Головна сторінка
@app.route('/')
def home():
    return render_template('home.html')

# Сторінка товарів (для Завдання 3)
@app.route('/products')
def products():
    # Імітуємо список товарів
    items = [
        {"name": "Ноутбук", "description": "Потужний ігровий ноутбук", "price": 45000, "image_url": "https://via.placeholder.com/150"},
        {"name": "Мишка", "description": "Бездротова, ергономічна", "price": 1200, "image_url": "https://via.placeholder.com/150"}
    ]
    return render_template('products.html', products=items)

# Сторінка профілю (для Завдання 4)
@app.route('/profile')
def profile():
    return render_template('profile.html')

# Сторінка контактів (для Завдання 5)
@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)