#!/bin/bash

# === CONFIG ===
PROJECT_NAME="tdd_final_project"

# === 1. Create project folder ===
mkdir $PROJECT_NAME
cd $PROJECT_NAME || exit

# === 2. Create virtual environment ===
python3 -m venv venv
source venv/bin/activate

# === 3. Install dependencies ===
pip install flask behave faker pytest coverage

# === 4. Save dependencies ===
pip freeze > requirements.txt

# === 5. Create folder structure ===
mkdir -p service tests features/steps

# === 6. Create files ===
touch service/routes.py
touch tests/factories.py tests/test_models.py tests/test_routes.py
touch features/products.feature features/steps/load_steps.py features/steps/web_steps.py
touch models.py README.md

# === 7. Print success message ===
echo "✅ Project '$PROJECT_NAME' created successfully!"
echo "📂 Structure:"
tree .

echo ""
echo "💡 Next steps:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run unit tests: python -m unittest discover tests"
echo "3. Run BDD tests: behave features"
