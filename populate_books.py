import os
import django

# Step 4a: Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms_django.settings')
django.setup()

from books.models import Book

# Step 4b: Dictionary of books
books = {
    "The Great Gatsby": ("F. Scott Fitzgerald", "A classic novel set in the 1920s."),
    "To Kill a Mockingbird": ("Harper Lee", "A novel about racial injustice."),
    "1984": ("George Orwell", "A dystopian novel about totalitarianism."),
    "Pride and Prejudice": ("Jane Austen", "A classic romance novel."),
    "The Catcher in the Rye": ("J.D. Salinger", "A story about teenage rebellion."),
}

# Step 4c: Add books to database
for title, (author, description) in books.items():
    if not Book.objects.filter(title=title).exists():
        Book.objects.create(title=title, author=author, description=description)
        print(f"Book added: {title}")

print("All books added successfully!")
