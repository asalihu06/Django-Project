import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from blog.models import Category, Post
from django.utils import timezone

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate the blog with sample data (categories, users, and posts)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before populating',
        )
        parser.add_argument(
            '--users',
            type=int,
            default=5,
            help='Number of sample users to create (default: 5)',
        )
        parser.add_argument(
            '--posts',
            type=int,
            default=20,
            help='Number of sample posts to create (default: 20)',
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Starting to populate the blog with sample data...')
        )

        # Clear existing data if requested
        if options['clear']:
            self.clear_data()

        # Create sample data
        categories = self.create_categories()
        users = self.create_users(options['users'])
        posts = self.create_posts(categories, users, options['posts'])

        self.stdout.write(
            self.style.SUCCESS(
                f'\nSuccessfully populated blog with:\n'
                f'  - {len(categories)} categories\n'
                f'  - {len(users)} users\n'
                f'  - {len(posts)} posts'
            )
        )

    def clear_data(self):
        """Clear existing sample data"""
        self.stdout.write('Clearing existing data...')
        
        # Delete posts first (due to foreign key constraints)
        Post.objects.all().delete()
        
        # Delete categories
        Category.objects.all().delete()
        
        # Delete sample users (but keep admin/staff users)
        User.objects.filter(is_staff=False, is_superuser=False).delete()
        
        self.stdout.write(self.style.SUCCESS('  Existing data cleared.'))

    def create_categories(self):
        """Create sample categories"""
        self.stdout.write('Creating categories...')
        
        category_data = [
            'Technology',
            'Lifestyle',
            'Travel',
            'Food & Cooking',
            'Health & Fitness',
            'Business',
            'Personal Development',
            'Art & Design',
            'Science',
            'Entertainment',
        ]
        
        categories = []
        for name in category_data:
            category, created = Category.objects.get_or_create(name=name)
            if created:
                categories.append(category)
                self.stdout.write(f'  Created category: {name}')
            else:
                categories.append(category)
                self.stdout.write(f'  Category already exists: {name}')
        
        return categories

    def create_users(self, count):
        """Create sample users"""
        self.stdout.write(f'Creating {count} sample users...')
        
        user_data = [
            {'email': 'john.doe@example.com', 'first_name': 'John', 'last_name': 'Doe'},
            {'email': 'jane.smith@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
            {'email': 'alex.johnson@example.com', 'first_name': 'Alex', 'last_name': 'Johnson'},
            {'email': 'sarah.wilson@example.com', 'first_name': 'Sarah', 'last_name': 'Wilson'},
            {'email': 'mike.brown@example.com', 'first_name': 'Mike', 'last_name': 'Brown'},
            {'email': 'emma.davis@example.com', 'first_name': 'Emma', 'last_name': 'Davis'},
            {'email': 'david.miller@example.com', 'first_name': 'David', 'last_name': 'Miller'},
            {'email': 'lisa.garcia@example.com', 'first_name': 'Lisa', 'last_name': 'Garcia'},
            {'email': 'chris.martinez@example.com', 'first_name': 'Chris', 'last_name': 'Martinez'},
            {'email': 'anna.taylor@example.com', 'first_name': 'Anna', 'last_name': 'Taylor'},
        ]
        
        users = []
        for i in range(min(count, len(user_data))):
            data = user_data[i]
            user, created = User.objects.get_or_create(
                email=data['email'],
                defaults={
                    'first_name': data['first_name'],
                    'last_name': data['last_name'],
                    'is_active': True,
                }
            )
            if created:
                user.set_password('password123')  # Default password for all sample users
                user.save()
                users.append(user)
                self.stdout.write(f'  Created user: {data["first_name"]} {data["last_name"]} ({data["email"]})')
            else:
                users.append(user)
                self.stdout.write(f'  User already exists: {data["email"]}')
        
        return users

    def create_posts(self, categories, users, count):
        """Create sample posts"""
        self.stdout.write(f'Creating {count} sample posts...')
        
        sample_posts = [
            {
                'title': 'Getting Started with Machine Learning',
                'content': '''Machine learning is transforming the way we approach problem-solving in technology. In this comprehensive guide, we'll explore the fundamentals of ML and how you can get started on your journey.

From understanding basic concepts like supervised and unsupervised learning to diving into practical applications, this post will provide you with a solid foundation. We'll cover popular algorithms, tools like Python and scikit-learn, and real-world examples that demonstrate the power of machine learning.

Whether you're a beginner or looking to refresh your knowledge, this guide will help you understand how machine learning can be applied to solve complex problems and drive innovation in various industries.''',
                'category': 'Technology'
            },
            {
                'title': 'The Art of Minimalist Living',
                'content': '''Minimalism isn't just about having fewer possessions—it's about making room for more of what matters. In our consumer-driven society, we often accumulate items without thinking about their true value or impact on our lives.

This post explores practical strategies for embracing minimalist living, from decluttering your physical space to simplifying your digital life. We'll discuss how to identify what truly adds value to your life and how to let go of the rest.

Discover how minimalism can reduce stress, increase focus, and create more time and energy for the things and people you love most. It's not about living with less—it's about living with intention.''',
                'category': 'Lifestyle'
            },
            {
                'title': 'Hidden Gems of Southeast Asia',
                'content': '''Southeast Asia offers incredible destinations beyond the typical tourist hotspots. From pristine beaches in remote islands to ancient temples hidden in lush jungles, there's so much to discover.

In this travel guide, I'll share my experiences visiting lesser-known destinations across Thailand, Vietnam, Indonesia, and the Philippines. You'll learn about local customs, must-try foods, and how to travel responsibly while supporting local communities.

Pack your bags for an adventure that will challenge your perspectives and create memories that will last a lifetime. These hidden gems offer authentic cultural experiences away from the crowds.''',
                'category': 'Travel'
            },
            {
                'title': 'Mastering the Perfect Pasta',
                'content': '''Cooking pasta perfectly is an art form that every home cook should master. It's not just about boiling water and timing—there are techniques that can transform your pasta dishes from ordinary to extraordinary.

In this detailed guide, we'll cover everything from selecting the right pasta shape for your sauce to achieving the perfect al dente texture. I'll share professional tips for making fresh pasta at home and creating complementary sauces that enhance rather than overpower.

Whether you're making a simple aglio e olio or a complex ragu, these techniques will elevate your pasta game and impress your family and friends.''',
                'category': 'Food & Cooking'
            },
            {
                'title': 'Building Healthy Habits That Stick',
                'content': '''We've all tried to build healthy habits only to give up after a few weeks. The key isn't willpower—it's understanding the psychology behind habit formation and using proven strategies to make lasting changes.

This post explores the science of habits and provides a practical framework for building routines that become automatic. From starting small to creating environmental cues, we'll cover strategies that work.

Learn how to stack habits, track progress effectively, and overcome common obstacles that derail our best intentions. Building healthy habits is a skill, and like any skill, it can be learned and improved.''',
                'category': 'Health & Fitness'
            },
            {
                'title': 'The Future of Remote Work',
                'content': '''Remote work has evolved from a temporary solution to a permanent fixture in the modern workplace. Companies and employees are discovering both the benefits and challenges of this new paradigm.

This comprehensive analysis explores how remote work is reshaping business practices, company culture, and work-life balance. We'll examine successful remote work strategies, essential tools and technologies, and predictions for the future.

From virtual collaboration techniques to maintaining team cohesion across time zones, learn how organizations are adapting and thriving in the remote work environment.''',
                'category': 'Business'
            },
            {
                'title': 'Photography Tips for Beginners',
                'content': '''Photography is a wonderful way to capture memories and express creativity. Whether you're using a smartphone or a professional camera, understanding basic principles can dramatically improve your photos.

In this beginner-friendly guide, we'll cover composition techniques, lighting fundamentals, and how to tell stories through images. You'll learn about the rule of thirds, leading lines, and how to find your unique photographic style.

Practice exercises and real-world examples will help you develop your eye for compelling images. Photography is about seeing the world differently and sharing your unique perspective with others.''',
                'category': 'Art & Design'
            },
            {
                'title': 'Understanding Climate Change',
                'content': '''Climate change is one of the most pressing challenges of our time, affecting ecosystems, weather patterns, and human societies worldwide. This post aims to explain the science behind climate change in accessible terms.

We'll explore the greenhouse effect, examine evidence from various scientific disciplines, and discuss both the causes and consequences of our changing climate. Understanding the data helps us make informed decisions about our future.

From individual actions to policy solutions, learn about the various approaches being taken to address climate change and how each of us can contribute to positive environmental change.''',
                'category': 'Science'
            },
            {
                'title': 'The Evolution of Streaming Entertainment',
                'content': '''The entertainment industry has undergone a dramatic transformation with the rise of streaming platforms. From Netflix's early days to the current streaming wars, we've witnessed a complete paradigm shift.

This post examines how streaming has changed content creation, distribution, and consumption. We'll look at the impact on traditional media, the rise of original content, and emerging trends in the industry.

Explore how algorithms influence what we watch, the global nature of streaming content, and what the future might hold for entertainment consumption in an increasingly digital world.''',
                'category': 'Entertainment'
            },
            {
                'title': 'Productivity Hacks for Entrepreneurs',
                'content': '''Entrepreneurship demands exceptional time management and productivity skills. With countless tasks competing for attention, successful entrepreneurs must master the art of working efficiently.

This post shares battle-tested productivity strategies from successful entrepreneurs. From time-blocking techniques to delegation frameworks, these methods have been proven in high-pressure startup environments.

Learn how to prioritize effectively, eliminate time-wasters, and create systems that scale with your business. Productivity isn't about working harder—it's about working smarter and focusing on what truly drives results.''',
                'category': 'Business'
            },
            {
                'title': 'Meditation for Busy People',
                'content': '''Finding time for meditation in a busy schedule can seem impossible, but even short sessions can provide significant benefits for mental health and well-being. This practical guide shows how to integrate mindfulness into daily life.

We'll explore various meditation techniques that can be done anywhere, from breathing exercises during commutes to walking meditations between meetings. The key is consistency, not duration.

Discover how meditation can reduce stress, improve focus, and enhance emotional regulation. With scientific backing and practical tips, you'll learn to make meditation a sustainable part of your routine.''',
                'category': 'Health & Fitness'
            },
            {
                'title': 'Sustainable Fashion Choices',
                'content': '''The fashion industry has a significant environmental impact, but consumers are increasingly seeking sustainable alternatives. This post explores how to make more conscious fashion choices without sacrificing style.

From understanding fabric choices to supporting ethical brands, we'll cover practical strategies for building a sustainable wardrobe. Learn about quality over quantity, proper garment care, and the circular fashion economy.

Discover how your fashion choices can reflect your values while still expressing your personal style. Sustainable fashion is about making informed decisions that benefit both you and the planet.''',
                'category': 'Lifestyle'
            },
            {
                'title': 'The Science of Sleep',
                'content': '''Quality sleep is fundamental to physical health, mental performance, and emotional well-being. Yet many people struggle with sleep issues without understanding the underlying science.

This comprehensive post explains sleep cycles, circadian rhythms, and the factors that influence sleep quality. You'll learn evidence-based strategies for improving your sleep hygiene and creating optimal conditions for rest.

From bedroom environment to pre-sleep routines, discover how small changes can lead to dramatic improvements in sleep quality and overall health. Better sleep leads to better days.''',
                'category': 'Science'
            },
            {
                'title': 'Digital Detox Strategies',
                'content': '''Our constant connection to digital devices can lead to information overload, decreased attention spans, and increased stress levels. A digital detox isn't about abandoning technology—it's about creating healthier boundaries.

This post provides practical strategies for reducing digital overwhelm while maintaining the benefits of technology. From notification management to creating tech-free zones, learn how to regain control.

Explore the psychological effects of constant connectivity and discover how periodic digital breaks can improve creativity, relationships, and overall well-being. Balance is the key to a healthy digital life.''',
                'category': 'Lifestyle'
            },
            {
                'title': 'The Art of Storytelling in Business',
                'content': '''Storytelling is one of the most powerful tools in business communication, whether you're pitching to investors, marketing to customers, or inspiring your team. Great stories create emotional connections that facts alone cannot achieve.

This post explores the elements of compelling business stories and provides frameworks for crafting narratives that resonate. From personal anecdotes to brand stories, learn how to communicate with impact.

Discover how successful leaders use storytelling to build trust, convey complex ideas simply, and create memorable experiences for their audiences. Every business has stories worth telling.''',
                'category': 'Business'
            },
        ]
        
        posts = []
        for i in range(count):
            if i < len(sample_posts):
                # Use predefined posts
                post_data = sample_posts[i]
            else:
                # Generate additional simple posts if count exceeds sample data
                categories_list = ['Technology', 'Lifestyle', 'Travel', 'Food & Cooking', 'Health & Fitness', 'Business', 'Personal Development', 'Art & Design', 'Science', 'Entertainment']
                post_data = {
                    'title': f'Sample Blog Post {i + 1}',
                    'content': f'''This is sample content for blog post {i + 1}. Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.

Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.

Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium.''',
                    'category': random.choice(categories_list)
                }
            
            # Select random author
            author = random.choice(users)
            
            # Find the category object
            post_category = None
            for cat in categories:
                if cat.name == post_data['category']:
                    post_category = cat
                    break
            
            if not post_category:
                post_category = random.choice(categories)
            
            # Random creation date (within the last 30 days)
            days_ago = random.randint(0, 30)
            creation_date = timezone.now() - timedelta(days=days_ago)
            
            # Create the post
            post = Post.objects.create(
                title=post_data['title'],
                content=post_data['content'],
                author=author,
                category=post_category,
                created_at=creation_date,
            )
            
            posts.append(post)
            self.stdout.write(f'  Created post: "{post_data["title"]}" by {author.get_full_name() or author.email}')
        
        return posts
