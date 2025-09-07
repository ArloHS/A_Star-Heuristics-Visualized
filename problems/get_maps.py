# Low Complexity Map: 5 cities, sparse connections
low_complexity_graph = {
    'Cape Town': [('Stellenbosch', 50), ('Paarl', 60)],
    'Stellenbosch': [('Cape Town', 50), ('Paarl', 30)],
    'Paarl': [('Cape Town', 60), ('Stellenbosch', 30), ('Worcester', 90)],
    'Worcester': [('Paarl', 90)],
}

low_complexity_coords = {
    'Cape Town': (-33.9, 18.4),
    'Stellenbosch': (-33.9, 18.9),
    'Paarl': (-33.7, 18.9),
    'Worcester': (-33.6, 19.4),
}

# Medium Complexity Map: 8 cities, moderate connections
medium_complexity_graph = {
    'Johannesburg': [('Pretoria', 60), ('Sandton', 20), ('Centurion', 40)],
    'Pretoria': [('Johannesburg', 60), ('Centurion', 30), ('Polokwane', 280)],
    'Sandton': [('Johannesburg', 20), ('Midrand', 15)],
    'Centurion': [('Johannesburg', 40), ('Pretoria', 30), ('Midrand', 25)],
    'Midrand': [('Sandton', 15), ('Centurion', 25), ('Randburg', 20)],
    'Randburg': [('Midrand', 20), ('Roodepoort', 15)],
    'Roodepoort': [('Randburg', 15)],
    'Polokwane': [('Pretoria', 280)],
}

medium_complexity_coords = {
    'Johannesburg': (-26.2, 28.0),
    'Pretoria': (-25.7, 28.2),
    'Sandton': (-26.1, 28.1),
    'Centurion': (-25.9, 28.2),
    'Midrand': (-26.0, 28.1),
    'Randburg': (-26.1, 27.9),
    'Roodepoort': (-26.2, 27.9),
    'Polokwane': (-23.9, 29.4),
}

# High Complexity Map: 12 cities, dense connections
high_complexity_graph = {
    'Durban': [('Pietermaritzburg', 80), ('Richards Bay', 180), ('Stanger', 100)],
    'Pietermaritzburg': [('Durban', 80), ('Howick', 30), ('Mooi River', 70)],
    'Richards Bay': [('Durban', 180), ('Empangeni', 20)],
    'Stanger': [('Durban', 100), ('Ballito', 40)],
    'Ballito': [('Stanger', 40), ('Umhlanga', 30)],
    'Umhlanga': [('Ballito', 30), ('Durban', 20)],
    'Howick': [('Pietermaritzburg', 30), ('Mooi River', 40), ('Nottingham Road', 25)],
    'Mooi River': [('Pietermaritzburg', 70), ('Howick', 40), ('Estcourt', 60)],
    'Estcourt': [('Mooi River', 60), ('Ladysmith', 90)],
    'Ladysmith': [('Estcourt', 90), ('Newcastle', 120)],
    'Newcastle': [('Ladysmith', 120), ('Dundee', 50)],
    'Dundee': [('Newcastle', 50)],
    'Empangeni': [('Richards Bay', 20)],
    'Nottingham Road': [('Howick', 25)],
}

high_complexity_coords = {
    'Durban': (-29.9, 31.0),
    'Pietermaritzburg': (-29.6, 30.4),
    'Richards Bay': (-28.8, 32.1),
    'Stanger': (-29.3, 31.3),
    'Ballito': (-29.5, 31.2),
    'Umhlanga': (-29.7, 31.1),
    'Howick': (-29.5, 30.2),
    'Mooi River': (-29.2, 30.0),
    'Estcourt': (-29.0, 29.9),
    'Ladysmith': (-28.6, 29.8),
    'Newcastle': (-27.8, 29.9),
    'Dundee': (-27.7, 30.2),
    'Empangeni': (-28.7, 32.0),
    'Nottingham Road': (-29.4, 30.0),
}

graph = low_complexity_graph
coords = low_complexity_coords