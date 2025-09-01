# Blog Population Script

This Django management command helps you populate your blog with realistic sample data for testing and development purposes.

## 🚀 Quick Start

### Option 1: Use the Batch File (Windows)
Simply double-click `populate.bat` to run the script with default settings.

### Option 2: Manual Command Line
```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate

# Basic usage - creates 20 posts and 5 users
python manage.py populate_blog

# Custom numbers
python manage.py populate_blog --posts 15 --users 3

# Clear existing data and repopulate
python manage.py populate_blog --clear --posts 10 --users 4
```

## 📊 What Gets Created

### Categories (10 total):
- Technology
- Lifestyle  
- Travel
- Food & Cooking
- Health & Fitness
- Business
- Personal Development
- Art & Design
- Science
- Entertainment

### Sample Users:
- john.doe@example.com (John Doe)
- jane.smith@example.com (Jane Smith)
- alex.johnson@example.com (Alex Johnson)
- sarah.wilson@example.com (Sarah Wilson)
- mike.brown@example.com (Mike Brown)
- emma.davis@example.com (Emma Davis)
- david.miller@example.com (David Miller)
- lisa.garcia@example.com (Lisa Garcia)
- chris.martinez@example.com (Chris Martinez)
- anna.taylor@example.com (Anna Taylor)

**Default password for all sample users: `password123`**

### Sample Posts:
High-quality, realistic blog posts including:
- **Technology**: Machine Learning guides, Remote Work insights
- **Lifestyle**: Minimalism, Healthy Habits, Digital Detox
- **Travel**: Southeast Asia adventures, Photography tips
- **Food**: Pasta mastery, Cooking techniques
- **Health**: Sleep science, Meditation guides
- **Business**: Productivity hacks, Storytelling in business
- **And many more diverse, engaging topics!**

## 🛠️ Command Options

| Option | Description | Default |
|--------|-------------|---------|
| `--posts NUMBER` | Number of posts to create | 20 |
| `--users NUMBER` | Number of users to create | 5 |
| `--clear` | Clear existing data first | False |
| `--help` | Show help message | - |

## 📝 Examples

### Create a small blog for testing:
```bash
python manage.py populate_blog --posts 8 --users 3
```

### Reset and create a large blog:
```bash
python manage.py populate_blog --clear --posts 50 --users 8
```

### Just add more posts to existing data:
```bash
python manage.py populate_blog --posts 10 --users 0
```

## 🔐 Login Credentials

After running the script, you can log in with any of the sample user accounts:

- **Email**: Use any of the emails listed above
- **Password**: `password123` (for all sample users)

Example: Login with `john.doe@example.com` / `password123`

## ⚠️ Important Notes

1. **Data Persistence**: Sample data persists until you run with `--clear` or manually delete it
2. **Admin Users**: The script won't delete admin/staff users when using `--clear`
3. **Random Dates**: Posts are created with random dates within the last 30 days
4. **Random Authors**: Posts are randomly assigned to the created sample users

## 🎯 Perfect For:

- ✅ Testing your blog's functionality
- ✅ Demonstrating the blog to others
- ✅ Development and styling work
- ✅ Performance testing with realistic data
- ✅ Screenshot and documentation purposes

## 🧹 Clean Up

To remove all sample data:
```bash
python manage.py populate_blog --clear --posts 0 --users 0
```

This will clear all posts, categories, and sample users (but preserve admin accounts).

---

**Happy blogging! 🎉**
