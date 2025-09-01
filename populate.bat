@echo off
echo Starting Django Blog Population Script...
echo.

REM Activate virtual environment
call venv\Scripts\activate

echo Virtual environment activated.
echo.

REM Run the populate command
echo Populating the blog with sample data...
python manage.py populate_blog --posts 15 --users 5

echo.
echo Population complete! You can now view your blog with sample data.
echo.
echo To clear existing data and repopulate, use:
echo python manage.py populate_blog --clear --posts 15 --users 5
echo.
echo Sample user credentials (all have password: password123):
echo - john.doe@example.com
echo - jane.smith@example.com
echo - alex.johnson@example.com
echo - sarah.wilson@example.com
echo - mike.brown@example.com
echo.
pause
