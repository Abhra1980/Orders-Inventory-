import os

# Define folder structure
folders = [
    "app",
    "app/routers",
    "app/utils",
    "tests",
]

# Define files to create
files = [
    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/database.py",
    "app/models.py",
    "app/schemas.py",
    "app/crud.py",
    "app/routers/products.py",
    "app/routers/orders.py",
    "app/routers/webhooks.py",
    "app/utils/security.py",
    "app/utils/exceptions.py",
    "tests/__init__.py",
    "tests/test_products.py",
    "tests/test_orders.py",
    "tests/test_webhooks.py",
    "requirements.txt",
    "render.yaml",
    "README.md",
    "postman_collection.json",
    "smoke_test.py",
]

# Create folders

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    
#create files

for file in files:
    with open(file, 'w', encoding='utf-8') as f:
        pass  # Create empty files
    
print("Project structure created successfully.")
