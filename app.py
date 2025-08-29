from flask import Flask, render_template, request, session, redirect, url_for, flash
from user_auth import register_user, authenticate_user
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route('/')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('room_input'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        success, msg = register_user(username, password)
        flash(msg)
        if success:
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        success, msg = authenticate_user(username, password)
        flash(msg)
        if success:
            session['username'] = username
            return redirect(url_for('room_input'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Logged out successfully.')
    return redirect(url_for('login'))

@app.route('/room_input', methods=['GET', 'POST'])
def room_input():
    if 'username' not in session:
        return redirect(url_for('login'))
    # Room type images mapping (customizable)
    room_type_images = {}  # All images deleted, empty mapping
    if request.method == 'POST':
        room_type = request.form['room_type']
        width = int(request.form['width'])
        length = int(request.form['length'])
        theme = request.form.get('theme', 'Modern')
        return redirect(url_for('room_suggestions', room_type=room_type, width=width, length=length, theme=theme))
    return render_template('room_input.html', username=session['username'], themes={
        'Modern': 'Sleek, minimal, neutral colors',
        'Romantic': 'Soft lighting, pastel colors, cozy fabrics',
        'Aesthetic': 'Trendy, visually pleasing, curated decor',
        'Bohemian': 'Eclectic, colorful, lots of patterns',
        'Elegant': 'Luxurious, gold accents, velvet, marble',
        'Hollywood Glam': 'Bold, dramatic, plush textures, metallics',
        'Industrial': 'Raw, unfinished, exposed brick, metal',
        'Rustic': 'Natural, wood, earthy tones',
        'Scandinavian': 'Bright, simple, functional',
        'Minimalist': 'Clean, uncluttered, monochrome',
        'Traditional': 'Classic, timeless, rich wood',
        'Coastal': 'Light, breezy, blue and white',
        'Art Deco': 'Geometric, bold, gold accents',
        'Mid-Century': 'Retro, organic shapes, muted colors',
        'Tropical': 'Lush, green, vibrant',
        'French Country': 'Soft, elegant, distressed wood',
        'Victorian': 'Ornate, rich colors, antique',
        'Farmhouse': 'Cozy, practical, vintage',
        'Zen': 'Calm, natural, minimal',
        'Urban': 'Trendy, city-inspired, compact',
        'Futuristic': 'High-tech, sleek, innovative'
    }, room_type_images=room_type_images)

@app.route('/room_suggestions')
def room_suggestions():
    if 'username' not in session:
        return redirect(url_for('login'))
    room_type = request.args.get('room_type')
    width = int(request.args.get('width'))
    length = int(request.args.get('length'))
    theme = request.args.get('theme', 'Modern')
    # Room and theme logic (same as before)
    layouts = {
        'bedroom': [['[Bed]', '[Lamp]', '[    ]'], ['[    ]', '[Table]', '[Chair]'], ['[Wardrobe]', '[    ]', '[Speaker]']],
        'living': [['[Sofa]', '[Table]', '[TV]'], ['[    ]', '[Rug]', '[Speaker]'], ['[Lamp]', '[    ]', '[Plant]']],
        'kitchen': [['[Fridge]', '[Sink]', '[Stove]'], ['[Table]', '[Chair]', '[Microwave]'], ['[    ]', '[Cabinet]', '[    ]']],
        'study': [['[Desk]', '[Lamp]', '[Bookshelf]'], ['[Chair]', '[PC]', '[    ]'], ['[Plant]', '[    ]', '[Whiteboard]']],
        'play': [['[Toy Box]', '[Mat]', '[    ]'], ['[Slide]', '[Table]', '[Chair]'], ['[Bookshelf]', '[    ]', '[Speaker]']],
        'workspace': [['[Desk]', '[Monitor]', '[Chair]'], ['[Lamp]', '[Cabinet]', '[Printer]'], ['[Whiteboard]', '[    ]', '[Plant]']],
        'studio': [['[Easel]', '[Canvas]', '[Lamp]'], ['[Table]', '[Chair]', '[Speaker]'], ['[Storage]', '[    ]', '[Plant]']],
        'bathroom': [['[Shower]', '[Sink]', '[Toilet]'], ['[Cabinet]', '[Mirror]', '[    ]'], ['[Towel Rack]', '[    ]', '[Laundry Basket]']],
        'dining': [['[Dining Table]', '[Chair]', '[Chair]'], ['[Chair]', '[Chair]', '[Buffet]'], ['[Plant]', '[    ]', '[Lamp]']],
        'balcony': [['[Chair]', '[Table]', '[Plant]'], ['[Swing]', '[    ]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']],
        'library': [['[Bookshelf]', '[Chair]', '[Lamp]'], ['[Table]', '[Reading Nook]', '[    ]'], ['[Plant]', '[    ]', '[    ]']],
        'music': [['[Piano]', '[Speaker]', '[Chair]'], ['[Guitar Stand]', '[Table]', '[Lamp]'], ['[Bookshelf]', '[    ]', '[Plant]']],
        'gaming': [['[Gaming Chair]', '[Desk]', '[Monitor]'], ['[Console]', '[Speaker]', '[Lamp]'], ['[Poster]', '[    ]', '[Plant]']],
        'guest': [['[Bed]', '[Lamp]', '[Chair]'], ['[Table]', '[Wardrobe]', '[    ]'], ['[Mirror]', '[    ]', '[Plant]']],
        'walkin_closet': [['[Shoe Rack]', '[Mirror]', '[Cabinet]'], ['[Hanger]', '[Bench]', '[    ]'], ['[Lamp]', '[    ]', '[Plant]']],
        'home_theater': [['[Recliner]', '[Recliner]', '[Recliner]'], ['[Table]', '[Projector]', '[Speaker]'], ['[Lamp]', '[    ]', '[Snack Bar]']],
        'bar': [['[Bar Counter]', '[Stool]', '[Stool]'], ['[Wine Rack]', '[Cabinet]', '[Lamp]'], ['[Plant]', '[    ]', '[    ]']],
        'foyer': [['[Shoe Rack]', '[Bench]', '[Mirror]'], ['[Plant]', '[Table]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']],
        'pantry': [['[Shelf]', '[Shelf]', '[Shelf]'], ['[Cabinet]', '[Table]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'utility': [['[Washing Machine]', '[Dryer]', '[Sink]'], ['[Cabinet]', '[Table]', '[    ]'], ['[Iron Board]', '[    ]', '[Plant]']],
        'sunroom': [['[Chair]', '[Table]', '[Plant]'], ['[Sofa]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'atrium': [['[Plant]', '[Bench]', '[Fountain]'], ['[Lamp]', '[    ]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'nursery': [['[Crib]', '[Changing Table]', '[Chair]'], ['[Toy Box]', '[Lamp]', '[    ]'], ['[Bookshelf]', '[    ]', '[Plant]']],
        'pet_room': [['[Pet Bed]', '[Toy Box]', '[Feeder]'], ['[Cabinet]', '[Lamp]', '[    ]'], ['[Plant]', '[    ]', '[    ]']],
        'meditation': [['[Mat]', '[Cushion]', '[Lamp]'], ['[Plant]', '[Table]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'craft': [['[Table]', '[Chair]', '[Lamp]'], ['[Storage]', '[Plant]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'wine_cellar': [['[Wine Rack]', '[Table]', '[Chair]'], ['[Cabinet]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'server_room': [['[Rack]', '[Monitor]', '[Chair]'], ['[Table]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'greenhouse': [['[Plant]', '[Plant]', '[Plant]'], ['[Table]', '[Chair]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']]
    }
    essentials_dict = {
        'bedroom': ['Bed', 'Lamp', 'Table', 'Chair', 'Wardrobe', 'Speaker', 'Nightstand', 'Mirror', 'Rug', 'Curtains', 'Bookshelf', 'Dresser', 'Alarm Clock', 'Art', 'Blanket', 'Pillow', 'Laundry Basket', 'Fan', 'Air Purifier', 'Smart Bulb', 'Smart Curtain', 'Sleep Tracker', 'Smart Plug', 'Smart AC', 'Smart TV', 'Smart Speaker', 'Smart Clock', 'Smart Mirror', 'Smart Diffuser', 'Smart Blinds', 'Smart Camera'],
        'living': ['Sofa', 'Table', 'TV', 'Rug', 'Speaker', 'Lamp', 'Plant', 'Bookshelf', 'Coffee Table', 'Curtains', 'Art', 'Cushion', 'Throw', 'Fireplace', 'Fan', 'Air Purifier', 'Smart TV', 'Smart Speaker', 'Smart Plug', 'Smart AC', 'Smart Thermostat', 'Smart Blinds', 'Smart Camera', 'Smart Diffuser', 'Smart Light Panel', 'Smart Clock', 'Smart Mirror', 'Smart Curtain', 'Smart Mood Light', 'Smart Projector'],
        'kitchen': ['Fridge', 'Sink', 'Stove', 'Table', 'Chair', 'Microwave', 'Cabinet', 'Toaster', 'Blender', 'Oven', 'Dishwasher', 'Pantry Shelf', 'Bar Stool', 'Island', 'Cookware', 'Utensils', 'Smart Fridge', 'Smart Coffee Maker', 'Smart Switch', 'Smart Speaker', 'Smart Plug', 'Smart Camera', 'Smart Diffuser', 'Smart Light Panel', 'Smart Clock', 'Smart Blinds', 'Smart AC', 'Smart TV', 'Smart Projector'],
        'study': ['Desk', 'Lamp', 'Bookshelf', 'Chair', 'PC', 'Plant', 'Whiteboard', 'Desk Organizer'],
        'play': ['Toy Box', 'Mat', 'Slide', 'Table', 'Chair', 'Bookshelf', 'Speaker', 'Soft Blocks'],
        'workspace': ['Desk', 'Monitor', 'Chair', 'Lamp', 'Cabinet', 'Printer', 'Whiteboard', 'Plant'],
        'studio': ['Easel', 'Canvas', 'Lamp', 'Table', 'Chair', 'Speaker', 'Storage', 'Plant', 'Art Supplies'],
        'bathroom': ['Shower', 'Sink', 'Toilet', 'Cabinet', 'Mirror', 'Towel Rack', 'Laundry Basket'],
        'dining': ['Dining Table', 'Chair', 'Buffet', 'Plant', 'Lamp'],
        'balcony': ['Chair', 'Table', 'Plant', 'Swing', 'Lamp'],
        'library': ['Bookshelf', 'Chair', 'Lamp', 'Table', 'Reading Nook'],
        'music': ['Piano', 'Speaker', 'Chair', 'Guitar Stand', 'Table', 'Lamp'],
        'gaming': ['Gaming Chair', 'Desk', 'Monitor', 'Console', 'Speaker', 'Lamp', 'Poster'],
        'guest': ['Bed', 'Lamp', 'Chair', 'Table', 'Wardrobe', 'Mirror', 'Plant'],
        'walkin_closet': ['Shoe Rack', 'Mirror', 'Cabinet', 'Hanger', 'Bench', 'Lamp', 'Plant'],
        'home_theater': ['Recliner', 'Table', 'Projector', 'Speaker', 'Lamp', 'Snack Bar'],
        'bar': ['Bar Counter', 'Stool', 'Wine Rack', 'Cabinet', 'Lamp', 'Plant'],
        'foyer': ['Shoe Rack', 'Bench', 'Mirror', 'Plant', 'Table', 'Lamp'],
        'pantry': ['Shelf', 'Cabinet', 'Table'],
        'utility': ['Washing Machine', 'Dryer', 'Sink', 'Cabinet', 'Table', 'Iron Board', 'Plant'],
        'sunroom': ['Chair', 'Table', 'Plant', 'Sofa', 'Lamp'],
        'atrium': ['Plant', 'Bench', 'Fountain', 'Lamp'],
        'nursery': ['Crib', 'Changing Table', 'Chair', 'Toy Box', 'Lamp', 'Bookshelf', 'Plant'],
        'pet_room': ['Pet Bed', 'Toy Box', 'Feeder', 'Cabinet', 'Lamp', 'Plant'],
        'meditation': ['Mat', 'Cushion', 'Lamp', 'Plant', 'Table'],
        'craft': ['Table', 'Chair', 'Lamp', 'Storage', 'Plant'],
        'wine_cellar': ['Wine Rack', 'Table', 'Chair', 'Cabinet', 'Lamp'],
        'server_room': ['Rack', 'Monitor', 'Chair', 'Table', 'Lamp'],
        'greenhouse': ['Plant', 'Table', 'Chair', 'Lamp']
    }
    # Add default essentials for new room types
    for rt in layouts:
        if rt not in essentials_dict:
            essentials_dict[rt] = ['Chair', 'Table', 'Lamp', 'Plant', 'Cabinet', 'Art', 'Smart Plug', 'Smart Speaker', 'Smart Light Panel', 'Smart Camera', 'Smart Clock', 'Smart Diffuser', 'Smart Blinds', 'Smart AC', 'Smart TV', 'Smart Projector', 'Bookshelf', 'Storage', 'Fan', 'Curtains', 'Mirror', 'Rug', 'Cushion', 'Throw', 'Bench', 'Shoe Rack', 'Laundry Basket', 'Whiteboard', 'Printer', 'Desk Organizer']
    smart_devices_dict = {
        'bedroom': [
            {'name': 'Smart Bulb', 'price': '₹800'},
            {'name': 'Alexa Echo Dot', 'price': '₹3,000'},
            {'name': 'Smart Curtain', 'price': '₹2,500'},
            {'name': 'Sleep Tracker', 'price': '₹1,200'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart AC', 'price': '₹30,000'},
            {'name': 'Smart TV', 'price': '₹25,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Clock', 'price': '₹2,000'},
            {'name': 'Smart Mirror', 'price': '₹10,000'}
        ],
        'living': [
            {'name': 'Smart TV', 'price': '₹25,000'},
            {'name': 'Smart Thermostat', 'price': '₹7,000'},
            {'name': 'Mood Lighting', 'price': '₹2,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart AC', 'price': '₹30,000'},
            {'name': 'Smart Blinds', 'price': '₹4,000'},
            {'name': 'Smart Camera', 'price': '₹5,000'},
            {'name': 'Smart Diffuser', 'price': '₹1,500'},
            {'name': 'Smart Light Panel', 'price': '₹4,000'}
        ],
        'kitchen': [
            {'name': 'Smart Switch', 'price': '₹1,200'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Fridge', 'price': '₹40,000'},
            {'name': 'Smart Coffee Maker', 'price': '₹5,000'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart Camera', 'price': '₹5,000'},
            {'name': 'Smart Diffuser', 'price': '₹1,500'},
            {'name': 'Smart Light Panel', 'price': '₹4,000'},
            {'name': 'Smart Clock', 'price': '₹2,000'},
            {'name': 'Smart Blinds', 'price': '₹4,000'}
        ],
        'study': [
            {'name': 'Smart Desk Lamp', 'price': '₹1,500'},
            {'name': 'Noise Cancelling Headphones', 'price': '₹8,000'},
            {'name': 'Smart Clock', 'price': '₹2,000'}
        ],
        'play': [
            {'name': 'Smart Toy', 'price': '₹2,500'},
            {'name': 'Interactive Speaker', 'price': '₹3,500'},
            {'name': 'Smart Night Light', 'price': '₹1,000'}
        ],
        'workspace': [
            {'name': 'Smart Monitor', 'price': '₹15,000'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart Air Purifier', 'price': '₹6,000'}
        ],
        'studio': [
            {'name': 'Smart Light Panel', 'price': '₹4,000'},
            {'name': 'Bluetooth Speaker', 'price': '₹2,000'},
            {'name': 'Smart AC', 'price': '₹30,000'}
        ],
        'bathroom': [
            {'name': 'Smart Mirror', 'price': '₹10,000'},
            {'name': 'Smart Shower', 'price': '₹15,000'},
            {'name': 'Smart Scale', 'price': '₹3,000'}
        ],
        'dining': [
            {'name': 'Smart Table', 'price': '₹20,000'},
            {'name': 'Smart Chair', 'price': '₹5,000'},
            {'name': 'Smart Lamp', 'price': '₹4,000'}
        ],
        'balcony': [
            {'name': 'Smart Outdoor Light', 'price': '₹2,500'},
            {'name': 'Smart Plant Watering System', 'price': '₹3,500'}
        ],
        'library': [
            {'name': 'Smart Bookshelf', 'price': '₹15,000'},
            {'name': 'Smart Reading Light', 'price': '₹2,000'}
        ],
        'music': [
            {'name': 'Smart Piano', 'price': '₹50,000'},
            {'name': 'Smart Guitar', 'price': '₹25,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'}
        ],
        'gaming': [
            {'name': 'Smart Gaming Chair', 'price': '₹10,000'},
            {'name': 'Smart Desk', 'price': '₹15,000'},
            {'name': 'Smart Monitor', 'price': '₹20,000'},
            {'name': 'Smart Console', 'price': '₹25,000'}
        ],
        'guest': [
            {'name': 'Smart Bed', 'price': '₹20,000'},
            {'name': 'Smart Lamp', 'price': '₹4,000'},
            {'name': 'Smart Mirror', 'price': '₹10,000'}
        ],
        'walkin_closet': [
            {'name': 'Smart Shoe Rack', 'price': '₹5,000'},
            {'name': 'Smart Mirror', 'price': '₹10,000'}
        ],
        'home_theater': [
            {'name': 'Smart Projector', 'price': '₹20,000'},
            {'name': 'Smart Screen', 'price': '₹15,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'}
        ],
        'bar': [
            {'name': 'Smart Wine Cooler', 'price': '₹10,000'},
            {'name': 'Smart Cocktail Maker', 'price': '₹15,000'}
        ],
        'foyer': [
            {'name': 'Smart Mirror', 'price': '₹10,000'},
            {'name': 'Smart Console Table', 'price': '₹15,000'}
        ],
        'pantry': [
            {'name': 'Smart Pantry Organizer', 'price': '₹10,000'},
            {'name': 'Smart Label Maker', 'price': '₹2,000'}
        ],
        'utility': [
            {'name': 'Smart Washing Machine', 'price': '₹15,000'},
            {'name': 'Smart Dryer', 'price': '₹15,000'}
        ],
        'sunroom': [
            {'name': 'Smart Sunshade', 'price': '₹5,000'},
            {'name': 'Smart Plant Care Sensor', 'price': '₹2,000'}
        ],
        'atrium': [
            {'name': 'Smart Fountain', 'price': '₹10,000'},
            {'name': 'Smart Bench', 'price': '₹5,000'}
        ],
        'nursery': [
            {'name': 'Smart Crib', 'price': '₹15,000'},
            {'name': 'Smart Changing Table', 'price': '₹10,000'}
        ],
        'pet_room': [
            {'name': 'Smart Pet Feeder', 'price': '₹5,000'},
            {'name': 'Smart Pet Camera', 'price': '₹3,000'}
        ],
        'meditation': [
            {'name': 'Smart Meditation Cushion', 'price': '₹2,000'},
            {'name': 'Smart Aroma Diffuser', 'price': '₹1,500'}
        ],
        'craft': [
            {'name': 'Smart Craft Table', 'price': '₹10,000'},
            {'name': 'Smart Storage Box', 'price': '₹2,000'}
        ],
        'wine_cellar': [
            {'name': 'Smart Wine Rack', 'price': '₹10,000'},
            {'name': 'Smart Wine Opener', 'price': '₹2,000'}
        ],
        'server_room': [
            {'name': 'Smart Rack', 'price': '₹10,000'},
            {'name': 'Smart Monitor', 'price': '₹15,000'}
        ],
        'greenhouse': [
            {'name': 'Smart Plant Monitor', 'price': '₹5,000'},
            {'name': 'Smart Greenhouse Controller', 'price': '₹10,000'}
        ]
    }
    # Add default smart devices for new room types
    default_devices = [
        {'name': 'Smart Plug', 'price': '₹900'},
        {'name': 'Smart Speaker', 'price': '₹3,000'},
        {'name': 'Smart Light Panel', 'price': '₹4,000'},
        {'name': 'Smart Camera', 'price': '₹5,000'},
        {'name': 'Smart Clock', 'price': '₹2,000'},
        {'name': 'Smart Diffuser', 'price': '₹1,500'},
        {'name': 'Smart Blinds', 'price': '₹4,000'},
        {'name': 'Smart AC', 'price': '₹30,000'},
        {'name': 'Smart TV', 'price': '₹25,000'},
        {'name': 'Smart Projector', 'price': '₹20,000'}
    ]
    for rt in layouts:
        if rt not in smart_devices_dict:
            smart_devices_dict[rt] = default_devices
    themes = {
        'Modern': 'Sleek, minimal, neutral colors',
        'Romantic': 'Soft lighting, pastel colors, cozy fabrics',
        'Aesthetic': 'Trendy, visually pleasing, curated decor',
        'Bohemian': 'Eclectic, colorful, lots of patterns',
        'Elegant': 'Luxurious, gold accents, velvet, marble',
        'Hollywood Glam': 'Bold, dramatic, plush textures, metallics',
        'Industrial': 'Raw, unfinished, exposed brick, metal',
        'Rustic': 'Natural, wood, earthy tones',
        'Scandinavian': 'Bright, simple, functional',
        'Minimalist': 'Clean, uncluttered, monochrome',
        'Traditional': 'Classic, timeless, rich wood',
        'Coastal': 'Light, breezy, blue and white',
        'Art Deco': 'Geometric, bold, gold accents',
        'Mid-Century': 'Retro, organic shapes, muted colors',
        'Tropical': 'Lush, green, vibrant',
        'French Country': 'Soft, elegant, distressed wood',
        'Victorian': 'Ornate, rich colors, antique',
        'Farmhouse': 'Cozy, practical, vintage',
        'Zen': 'Calm, natural, minimal',
        'Urban': 'Trendy, city-inspired, compact',
        'Futuristic': 'High-tech, sleek, innovative'
    }
    # Fallbacks
    layout = layouts.get(room_type, [['[    ]' for _ in range(3)] for _ in range(3)])
    essentials = essentials_dict.get(room_type, [])[:10]
    smart_devices = smart_devices_dict.get(room_type, [])[:10]
    theme_desc = themes.get(theme, 'Custom style')
    return render_template('room_suggestions.html', username=session['username'], layout=layout, essentials=essentials, room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, smart_devices=smart_devices, themes=themes)

@app.route('/furniture_suggestions')
def furniture_suggestions():
    if 'username' not in session:
        return redirect(url_for('login'))
    room_type = request.args.get('room_type')
    theme = request.args.get('theme', 'Modern')
    budget = request.args.get('budget', 'any')
    eco = request.args.get('eco', 'any')
    smart = request.args.get('smart', 'any')
    # Only show Air Purifier and Indoor Plant for all rooms and themes
    furniture_db = [
        {
            'name': 'Air Purifier',
            'type': 'appliance',
            'room': 'any',
            'theme': 'any',
            'price': 12000,
            'eco': False,
            'smart': True,
            'url': 'https://www.flipkart.com/philips-ac0950-60-cadr-250-m3-h-covers-up-300-sqft-digital-portable-room-air-purifier/p/itm73db5570fd2f9?pid=APFH3YFGRMSZQKYR&lid=LSTAPFH3YFGRMSZQKYROR7URU&marketplace=FLIPKART&cmpid=content_air-purifier_8965229628_gmc',
            'image_url': 'https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=400&q=80'
        },
        {
            'name': 'Indoor Plant',
            'type': 'plant',
            'room': 'any',
            'theme': 'any',
            'price': 1500,
            'eco': True,
            'smart': False,
            'url': 'https://www.ikea.com/in/en/p/fejka-artificial-potted-plant-in-outdoor-eucalyptus-20452369/?msclkid=81ed26ecf6e712d427374e7562f4b6db&utm_source=bing&utm_medium=cpc&utm_campaign=IN_ActivateConsumerLed_Purchasebehaviour_0_FY25_Perf_Bing_Shopping_All&utm_term=4588055870847128&utm_content=Ad%20group%20%231',
            'image_url': 'https://images.unsplash.com/photo-1465101178521-c1a9136a3b99?auto=format&fit=crop&w=400&q=80'
        }
    ]
    # Filtering
    # Normalize room_type and theme for matching
    def normalize(s):
        return s.strip().lower().replace(' ', '') if s else ''
    norm_room_type = normalize(room_type)
    norm_theme = normalize(theme)
    
    def room_match(f):
        # Allow partial match in either direction, e.g., 'living' in 'livingroom' or vice versa
        return norm_room_type in normalize(f['room']) or normalize(f['room']) in norm_room_type or f['room'] == 'any'
    def theme_match(f):
        return norm_theme == normalize(f['theme']) or f['theme'] == 'any'

    filtered = [f for f in furniture_db if room_match(f) and theme_match(f)]
    if budget != 'any':
        try:
            max_budget = int(budget)
            filtered = [f for f in filtered if f['price'] <= max_budget]
        except:
            pass
    if eco == 'yes':
        filtered = [f for f in filtered if f['eco']]
    if eco == 'no':
        filtered = [f for f in filtered if not f['eco']]
    if smart == 'yes':
        filtered = [f for f in filtered if f['smart']]
    if smart == 'no':
        filtered = [f for f in filtered if not f['smart']]
    return render_template('furniture_suggestions.html', username=session['username'], furniture=filtered, room_type=room_type, theme=theme, budget=budget, eco=eco, smart=smart)

import requests
from io import BytesIO
from flask import send_file

# Helper: Generate prompt for AI image
def generate_room_prompt(room_type, width, length, theme, furniture, smart_devices):
    items = ', '.join(furniture + [d['name'] for d in smart_devices])
    return f"A realistic {theme} {room_type} interior, {width}x{length} ft, with {items}, high quality, photorealistic, well-lit, stylish, cozy, trending on Pinterest."

@app.route('/final_room', methods=['GET', 'POST'])
def final_room():
    if 'username' not in session:
        return redirect(url_for('login'))
    # Get user selections from query or form
    room_type = request.args.get('room_type', 'living')
    width = int(request.args.get('width', 12))
    length = int(request.args.get('length', 14))
    theme = request.args.get('theme', 'Modern')
    # For demo, use essentials and smart_devices from room_suggestions logic
    # Reuse the same layouts, essentials_dict, smart_devices_dict, and themes as in room_suggestions
    layouts = {
        'bedroom': [['[Bed]', '[Lamp]', '[    ]'], ['[    ]', '[Table]', '[Chair]'], ['[Wardrobe]', '[    ]', '[Speaker]']],
        'living': [['[Sofa]', '[Table]', '[TV]'], ['[    ]', '[Rug]', '[Speaker]'], ['[Lamp]', '[    ]', '[Plant]']],
        'kitchen': [['[Fridge]', '[Sink]', '[Stove]'], ['[Table]', '[Chair]', '[Microwave]'], ['[    ]', '[Cabinet]', '[    ]']],
        'study': [['[Desk]', '[Lamp]', '[Bookshelf]'], ['[Chair]', '[PC]', '[    ]'], ['[Plant]', '[    ]', '[Whiteboard]']],
        'play': [['[Toy Box]', '[Mat]', '[    ]'], ['[Slide]', '[Table]', '[Chair]'], ['[Bookshelf]', '[    ]', '[Speaker]']],
        'workspace': [['[Desk]', '[Monitor]', '[Chair]'], ['[Lamp]', '[Cabinet]', '[Printer]'], ['[Whiteboard]', '[    ]', '[Plant]']],
        'studio': [['[Easel]', '[Canvas]', '[Lamp]'], ['[Table]', '[Chair]', '[Speaker]'], ['[Storage]', '[    ]', '[Plant]']],
        'bathroom': [['[Shower]', '[Sink]', '[Toilet]'], ['[Cabinet]', '[Mirror]', '[    ]'], ['[Towel Rack]', '[    ]', '[Laundry Basket]']],
        'dining': [['[Dining Table]', '[Chair]', '[Chair]'], ['[Chair]', '[Chair]', '[Buffet]'], ['[Plant]', '[    ]', '[Lamp]']],
        'balcony': [['[Chair]', '[Table]', '[Plant]'], ['[Swing]', '[    ]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']],
        'library': [['[Bookshelf]', '[Chair]', '[Lamp]'], ['[Table]', '[Reading Nook]', '[    ]'], ['[Plant]', '[    ]', '[    ]']],
        'music': [['[Piano]', '[Speaker]', '[Chair]'], ['[Guitar Stand]', '[Table]', '[Lamp]'], ['[Bookshelf]', '[    ]', '[Plant]']],
        'gaming': [['[Gaming Chair]', '[Desk]', '[Monitor]'], ['[Console]', '[Speaker]', '[Lamp]'], ['[Poster]', '[    ]', '[Plant]']],
        'guest': [['[Bed]', '[Lamp]', '[Chair]'], ['[Table]', '[Wardrobe]', '[    ]'], ['[Mirror]', '[    ]', '[Plant]']],
        'walkin_closet': [['[Shoe Rack]', '[Mirror]', '[Cabinet]'], ['[Hanger]', '[Bench]', '[    ]'], ['[Lamp]', '[    ]', '[Plant]']],
        'home_theater': [['[Recliner]', '[Recliner]', '[Recliner]'], ['[Table]', '[Projector]', '[Speaker]'], ['[Lamp]', '[    ]', '[Snack Bar]']],
        'bar': [['[Bar Counter]', '[Stool]', '[Stool]'], ['[Wine Rack]', '[Cabinet]', '[Lamp]'], ['[Plant]', '[    ]', '[    ]']],
        'foyer': [['[Shoe Rack]', '[Bench]', '[Mirror]'], ['[Plant]', '[Table]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']],
        'pantry': [['[Shelf]', '[Shelf]', '[Shelf]'], ['[Cabinet]', '[Table]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'utility': [['[Washing Machine]', '[Dryer]', '[Sink]'], ['[Cabinet]', '[Table]', '[    ]'], ['[Iron Board]', '[    ]', '[Plant]']],
        'sunroom': [['[Chair]', '[Table]', '[Plant]'], ['[Sofa]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'atrium': [['[Plant]', '[Bench]', '[Fountain]'], ['[Lamp]', '[    ]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'nursery': [['[Crib]', '[Changing Table]', '[Chair]'], ['[Toy Box]', '[Lamp]', '[    ]'], ['[Bookshelf]', '[    ]', '[Plant]']],
        'pet_room': [['[Pet Bed]', '[Toy Box]', '[Feeder]'], ['[Cabinet]', '[Lamp]', '[    ]'], ['[Plant]', '[    ]', '[    ]']],
        'meditation': [['[Mat]', '[Cushion]', '[Lamp]'], ['[Plant]', '[Table]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'craft': [['[Table]', '[Chair]', '[Lamp]'], ['[Storage]', '[Plant]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'wine_cellar': [['[Wine Rack]', '[Table]', '[Chair]'], ['[Cabinet]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'server_room': [['[Rack]', '[Monitor]', '[Chair]'], ['[Table]', '[Lamp]', '[    ]'], ['[    ]', '[    ]', '[    ]']],
        'greenhouse': [['[Plant]', '[Plant]', '[Plant]'], ['[Table]', '[Chair]', '[Lamp]'], ['[    ]', '[    ]', '[    ]']]
    }
    essentials_dict = {
        'bedroom': ['Bed', 'Lamp', 'Table', 'Chair', 'Wardrobe', 'Speaker', 'Nightstand', 'Mirror', 'Rug', 'Curtains', 'Bookshelf', 'Dresser', 'Alarm Clock', 'Art', 'Blanket', 'Pillow', 'Laundry Basket', 'Fan', 'Air Purifier', 'Smart Bulb', 'Smart Curtain', 'Sleep Tracker', 'Smart Plug', 'Smart AC', 'Smart TV', 'Smart Speaker', 'Smart Clock', 'Smart Mirror', 'Smart Diffuser', 'Smart Blinds', 'Smart Camera'],
        'living': ['Sofa', 'Table', 'TV', 'Rug', 'Speaker', 'Lamp', 'Plant', 'Bookshelf', 'Coffee Table', 'Curtains', 'Art', 'Cushion', 'Throw', 'Fireplace', 'Fan', 'Air Purifier', 'Smart TV', 'Smart Speaker', 'Smart Plug', 'Smart AC', 'Smart Thermostat', 'Smart Blinds', 'Smart Camera', 'Smart Diffuser', 'Smart Light Panel', 'Smart Clock', 'Smart Mirror', 'Smart Curtain', 'Smart Mood Light', 'Smart Projector'],
        'kitchen': ['Fridge', 'Sink', 'Stove', 'Table', 'Chair', 'Microwave', 'Cabinet', 'Toaster', 'Blender', 'Oven', 'Dishwasher', 'Pantry Shelf', 'Bar Stool', 'Island', 'Cookware', 'Utensils', 'Smart Fridge', 'Smart Coffee Maker', 'Smart Switch', 'Smart Speaker', 'Smart Plug', 'Smart Camera', 'Smart Diffuser', 'Smart Light Panel', 'Smart Clock', 'Smart Blinds', 'Smart AC', 'Smart TV', 'Smart Projector'],
        'study': ['Desk', 'Lamp', 'Bookshelf', 'Chair', 'PC', 'Plant', 'Whiteboard', 'Desk Organizer'],
        'play': ['Toy Box', 'Mat', 'Slide', 'Table', 'Chair', 'Bookshelf', 'Speaker', 'Soft Blocks'],
        'workspace': ['Desk', 'Monitor', 'Chair', 'Lamp', 'Cabinet', 'Printer', 'Whiteboard', 'Plant'],
        'studio': ['Easel', 'Canvas', 'Lamp', 'Table', 'Chair', 'Speaker', 'Storage', 'Plant', 'Art Supplies'],
        'bathroom': ['Shower', 'Sink', 'Toilet', 'Cabinet', 'Mirror', 'Towel Rack', 'Laundry Basket'],
        'dining': ['Dining Table', 'Chair', 'Buffet', 'Plant', 'Lamp'],
        'balcony': ['Chair', 'Table', 'Plant', 'Swing', 'Lamp'],
        'library': ['Bookshelf', 'Chair', 'Lamp', 'Table', 'Reading Nook'],
        'music': ['Piano', 'Speaker', 'Chair', 'Guitar Stand', 'Table', 'Lamp'],
        'gaming': ['Gaming Chair', 'Desk', 'Monitor', 'Console', 'Speaker', 'Lamp', 'Poster'],
        'guest': ['Bed', 'Lamp', 'Chair', 'Table', 'Wardrobe', 'Mirror', 'Plant'],
        'walkin_closet': ['Shoe Rack', 'Mirror', 'Cabinet', 'Hanger', 'Bench', 'Lamp', 'Plant'],
        'home_theater': ['Recliner', 'Table', 'Projector', 'Speaker', 'Lamp', 'Snack Bar'],
        'bar': ['Bar Counter', 'Stool', 'Wine Rack', 'Cabinet', 'Lamp', 'Plant'],
        'foyer': ['Shoe Rack', 'Bench', 'Mirror', 'Plant', 'Table', 'Lamp'],
        'pantry': ['Shelf', 'Cabinet', 'Table'],
        'utility': ['Washing Machine', 'Dryer', 'Sink', 'Cabinet', 'Table', 'Iron Board', 'Plant'],
        'sunroom': ['Chair', 'Table', 'Plant', 'Sofa', 'Lamp'],
        'atrium': ['Plant', 'Bench', 'Fountain', 'Lamp'],
        'nursery': ['Crib', 'Changing Table', 'Chair', 'Toy Box', 'Lamp', 'Bookshelf', 'Plant'],
        'pet_room': ['Pet Bed', 'Toy Box', 'Feeder', 'Cabinet', 'Lamp', 'Plant'],
        'meditation': ['Mat', 'Cushion', 'Lamp', 'Plant', 'Table'],
        'craft': ['Table', 'Chair', 'Lamp', 'Storage', 'Plant'],
        'wine_cellar': ['Wine Rack', 'Table', 'Chair', 'Cabinet', 'Lamp'],
        'server_room': ['Rack', 'Monitor', 'Chair', 'Table', 'Lamp'],
        'greenhouse': ['Plant', 'Table', 'Chair', 'Lamp']
    }
    # Add default essentials for new room types
    for rt in layouts:
        if rt not in essentials_dict:
            essentials_dict[rt] = ['Chair', 'Table', 'Lamp', 'Plant', 'Cabinet', 'Art', 'Smart Plug', 'Smart Speaker', 'Smart Light Panel', 'Smart Camera', 'Smart Clock', 'Smart Diffuser', 'Smart Blinds', 'Smart AC', 'Smart TV', 'Smart Projector', 'Bookshelf', 'Storage', 'Fan', 'Curtains', 'Mirror', 'Rug', 'Cushion', 'Throw', 'Bench', 'Shoe Rack', 'Laundry Basket', 'Whiteboard', 'Printer', 'Desk Organizer']
    smart_devices_dict = {
        'bedroom': [
            {'name': 'Smart Bulb', 'price': '₹800'},
            {'name': 'Alexa Echo Dot', 'price': '₹3,000'},
            {'name': 'Smart Curtain', 'price': '₹2,500'},
            {'name': 'Sleep Tracker', 'price': '₹1,200'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart AC', 'price': '₹30,000'},
            {'name': 'Smart TV', 'price': '₹25,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Clock', 'price': '₹2,000'},
            {'name': 'Smart Mirror', 'price': '₹10,000'}
        ],
        'living': [
            {'name': 'Smart TV', 'price': '₹25,000'},
            {'name': 'Smart Thermostat', 'price': '₹7,000'},
            {'name': 'Mood Lighting', 'price': '₹2,000'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart AC', 'price': '₹30,000'},
            {'name': 'Smart Blinds', 'price': '₹4,000'},
            {'name': 'Smart Camera', 'price': '₹5,000'},
            {'name': 'Smart Diffuser', 'price': '₹1,500'},
            {'name': 'Smart Light Panel', 'price': '₹4,000'}
        ],
        'kitchen': [
            {'name': 'Smart Switch', 'price': '₹1,200'},
            {'name': 'Smart Speaker', 'price': '₹3,000'},
            {'name': 'Smart Fridge', 'price': '₹40,000'},
            {'name': 'Smart Coffee Maker', 'price': '₹5,000'},
            {'name': 'Smart Plug', 'price': '₹900'},
            {'name': 'Smart Camera', 'price': '₹5,000'},
            {'name': 'Smart Diffuser', 'price': '₹1,500'},
            {'name': 'Smart Light Panel', 'price': '₹4,000'},
            {'name': 'Smart Clock', 'price': '₹2,000'},
            {'name': 'Smart Blinds', 'price': '₹4,000'}
        ],
        # ... (repeat for all room types as above)
    }
    # Add default smart devices for new room types
    default_devices = [
        {'name': 'Smart Plug', 'price': '₹900'},
        {'name': 'Smart Speaker', 'price': '₹3,000'},
        {'name': 'Smart Light Panel', 'price': '₹4,000'},
        {'name': 'Smart Camera', 'price': '₹5,000'},
        {'name': 'Smart Clock', 'price': '₹2,000'},
        {'name': 'Smart Diffuser', 'price': '₹1,500'},
        {'name': 'Smart Blinds', 'price': '₹4,000'},
        {'name': 'Smart AC', 'price': '₹30,000'},
        {'name': 'Smart TV', 'price': '₹25,000'},
        {'name': 'Smart Projector', 'price': '₹20,000'}
    ]
    for rt in layouts:
        if rt not in smart_devices_dict:
            smart_devices_dict[rt] = default_devices
    themes = {
        'Modern': 'Sleek, minimal, neutral colors',
        'Romantic': 'Soft lighting, pastel colors, cozy fabrics',
        'Aesthetic': 'Trendy, visually pleasing, curated decor',
        'Bohemian': 'Eclectic, colorful, lots of patterns',
        'Elegant': 'Luxurious, gold accents, velvet, marble',
        'Hollywood Glam': 'Bold, dramatic, plush textures, metallics',
        'Industrial': 'Raw, unfinished, exposed brick, metal',
        'Rustic': 'Natural, wood, earthy tones',
        'Scandinavian': 'Bright, simple, functional',
        'Minimalist': 'Clean, uncluttered, monochrome',
        'Traditional': 'Classic, timeless, rich wood',
        'Coastal': 'Light, breezy, blue and white',
        'Art Deco': 'Geometric, bold, gold accents',
        'Mid-Century': 'Retro, organic shapes, muted colors',
        'Tropical': 'Lush, green, vibrant',
        'French Country': 'Soft, elegant, distressed wood',
        'Victorian': 'Ornate, rich colors, antique',
        'Farmhouse': 'Cozy, practical, vintage',
        'Zen': 'Calm, natural, minimal',
        'Urban': 'Trendy, city-inspired, compact',
        'Futuristic': 'High-tech, sleek, innovative'
    }
    essentials = essentials_dict.get(room_type, [])[:10]
    smart_devices = smart_devices_dict.get(room_type, [])[:5]
    theme_desc = themes.get(theme, 'Custom style')
    # Special case: Minimalistic Bedroom
    link_url = None
    image_url = None
    error = None
    caption = f"{theme} {room_type.title()} | {width}x{length} ft | {', '.join([d['name'] for d in smart_devices])}"
    # Show special image for bedroom (Minimalistic)
    if room_type.lower() == 'bedroom':
        link_url = "https://media.designcafe.com/wp-content/uploads/2020/05/26130817/minimalist-bedroom-design.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any bathroom theme
    if room_type.lower() == 'bathroom':
        link_url = "https://cdn-bnokp.nitrocdn.com/QNoeDwCprhACHQcnEmHgXDhDpbEOlRHH/assets/images/optimized/rev-d849ade/www.decorilla.com/online-decorating/wp-content/uploads/2024/12/Smart-bathroom-interior-design-ideas-by-Decorilla-1-2048x1148.jpeg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any dining room theme
    if room_type.lower() == 'dining':
        link_url = "https://st.hzcdn.com/simgs/ff514601080b42c4_14-8558/home-design.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any balcony theme
    if room_type.lower() == 'balcony':
        link_url = "https://www.ikea.com/images/a-small-balcony-on-a-yellow-apartment-building-a-white-sofa--c1f96de1177ecfedc73a9651dd94ecf0.jpg?f=xl"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any library theme
    if room_type.lower() == 'library':
        link_url = "https://images.squarespace-cdn.com/content/v1/534ad50ae4b04a5110f5ae72/f0cd330d-46de-4f2e-864a-31e2741cf6ae/Salle+Ovale%2C+BNF+Richelieu%2C+Henri+Labrouste%2C+1936.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any music room theme
    if room_type.lower() == 'music':
        link_url = "https://foyr.com/learn/wp-content/uploads/2022/03/music-room-decor-ideas.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any gaming room theme
    if room_type.lower() == 'gaming':
        link_url = "https://i.ytimg.com/vi/EA0YC9m6D4s/maxresdefault.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any guest room theme
    if room_type.lower() == 'guest':
        link_url = "https://www.thespruce.com/thmb/_xQMAqSNbX2bjnfXDKOdtaZRFaI=/2048x0/filters:no_upscale():max_bytes(150000):strip_icc()/put-together-a-perfect-guest-room-1976987-hero-223e3e8f697e4b13b62ad4fe898d492d.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any walk-in closet theme
    if room_type.lower() == 'walkin_closet':
        link_url = "https://i.pinimg.com/736x/48/00/31/48003193098804d4b11a135011bdb3dd.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any home theatre theme
    if room_type.lower() == 'home_theater':
        link_url = "https://st.hzcdn.com/simgs/pictures/home-theatres/anuragam-house-studio-adapl-img~b28155a00b4c770e_14-6586-1-0e6e9ad.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any bar theme
    if room_type.lower() == 'bar':
        link_url = "https://zhc.in/wp-content/uploads/2025/01/luxury-bar-design-e1735903330475.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any foyer theme
    if room_type.lower() == 'foyer':
        link_url = "https://www.bhg.com/thmb/xLcrnJ0xNj5kXIVVow8-KmU3WR0=/2667x0/filters:no_upscale():strip_icc()/Home-entryway-Dg0qnwbWa6xBNEFYFwktYb-fe0b8d4187f84557879371f1725556e3.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any pantry theme
    if room_type.lower() == 'pantry':
        link_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/0/04/Residential-pantry.jpg/500px-Residential-pantry.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any utility room theme
    if room_type.lower() == 'utility':
        link_url = "https://www.nobiliaindia.com/images/utility-room/hauswirtschaftsraum_laser3.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any sunroom theme
    if room_type.lower() == 'sunroom':
        link_url = "https://www.thespruce.com/thmb/U2SbKzHDXzCL1YMYXi6bbp-ix4E=/3865x0/filters:no_upscale():max_bytes(150000):strip_icc()/oak-sunroom-with-ivy-97971202-57efdae35f9b586c359c13e7.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any atrium theme
    if room_type.lower() == 'atrium':
        link_url = "https://cdn.decoist.com/wp-content/uploads/2020/04/Vintage-wooden-panels-and-awesome-patterned-tiles-bring-color-and-uniqueness-to-this-modern-atrium-92518.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any nursery theme
    if room_type.lower() == 'nursery':
        link_url = "https://www.swamynursery.in/images/slider5.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any pet room theme
    if room_type.lower() == 'pet_room':
        link_url = "https://media.architecturaldigest.com/photos/6256cf15adcca64db3c50b09/master/w_1600%2Cc_limit/IMG_4007.jpeg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any meditation room theme
    if room_type.lower() == 'meditation':
        link_url = "https://static.vecteezy.com/system/resources/previews/056/248/983/large_2x/yoga-room-overlooking-lush-tropical-forest-creating-tranquil-meditation-space-photo.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any craft room theme
    if room_type.lower() == 'craft':
        link_url = "https://www.designeatrepeat.com/wp-content/uploads/2019/01/craft-room-wall-grid-organizers-web-1-680x981.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any wine cellar theme
    if room_type.lower() == 'wine_cellar':
        link_url = "https://images.squarespace-cdn.com/content/v1/5a0d88b3d55b415e4b725ff8/1510865718781-TH3L9W7C7QFFE9RGIJX9/image-asset.jpeg?format=2500w"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any server room theme
    if room_type.lower() == 'server_room':
        link_url = "https://www.poweradmin.com/blog/wp-content/uploads/2020/10/1-1.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any greenhouse theme
    if room_type.lower() == 'greenhouse':
        link_url = "https://i0.wp.com/www.ecomena.org/wp-content/uploads/2018/12/modern-greenhouse-design.jpg?ssl=1"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any living room theme
    if room_type.lower() == 'living':
        link_url = "https://www.bkciandre.com/wp-content/uploads/2024/11/Sophisticated-living-room-with-TV-wall-sleek-seating-and-decor.webp"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any kitchen theme
    if room_type.lower() == 'kitchen':
        link_url = "https://hips.hearstapps.com/hmg-prod/images/edc100124gambrel-006-66e0bc34ac150.jpg?crop=0.688xw:1.00xh;0.276xw,0&resize=1120:*"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any study room theme
    if room_type.lower() == 'study':
        link_url = "https://dropinblog.net/cdn-cgi/image/fit=scale-down,width=1200/34252894/files/featured/Blog_Heros__4__57.webp"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any play area theme
    if room_type.lower() == 'play':
        link_url = "https://images.venuebookingz.com/31385-1698928138-wm-playzone-1.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any workspace theme
    if room_type.lower() == 'workspace':
        link_url = "https://www.goodworks.in/wp-content/uploads/2019/03/freelancers-in-coworking-space.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # Show specified image for any studio theme
    if room_type.lower() == 'studio':
        link_url = "https://www.cineviewstudios.com/wp-content/uploads/2024/11/photography-studio-hire-for-magazine-cover-photoshoot.jpg"
        return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, link_url=link_url, caption=caption, error=error)
    # ...existing code for image generation...
    prompt = generate_room_prompt(room_type, width, length, theme, essentials, smart_devices)
    if request.method == 'POST' or request.args.get('regenerate') == '1':
        try:
            api_token = os.getenv('SD_API_TOKEN')
            headers = {"Authorization": f"Token {api_token}"}
            data = {"prompt": prompt, "width": 512, "height": 384}
            resp = requests.post("https://api.replicate.com/v1/predictions", json=data, headers=headers)
            if resp.status_code == 200:
                result = resp.json()
                image_url = result.get('output', [None])[0]
            else:
                error = f"Image generation failed: {resp.text}"
        except Exception as e:
            error = str(e)
    if not image_url:
        image_url = None
    return render_template('final_room.html', username=session['username'], room_type=room_type, width=width, length=length, theme=theme, theme_desc=theme_desc, essentials=essentials, smart_devices=smart_devices, image_url=image_url, caption=caption, error=error)

# Download image endpoint
@app.route('/download_room_image')
def download_room_image():
    image_url = request.args.get('image_url')
    if not image_url:
        return "No image URL provided", 400
    try:
        resp = requests.get(image_url)
        return send_file(BytesIO(resp.content), mimetype='image/jpeg', as_attachment=True, download_name='final_room.jpg')
    except Exception as e:
        return str(e), 500

if __name__ == '__main__':
    app.run(debug=True)
