from django.core.management.base import BaseCommand
from api.models import Faculty, Level, Chapter, Question

class Command(BaseCommand):
    help = 'Seeds the database with initial Loksewa data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Clear existing data
        Question.objects.all().delete()
        Chapter.objects.all().delete()
        Level.objects.all().delete()
        Faculty.objects.all().delete()

        # Faculty 1: Computer Operator
        f1 = Faculty.objects.create(name='Computer Operator')
        
        # Levels for Computer Operator
        l1_f1 = Level.objects.create(name='Level 4', faculty=f1)
        l2_f1 = Level.objects.create(name='Level 5', faculty=f1)

        # Chapters for Level 4
        c1_l1 = Chapter.objects.create(name='Computer Fundamentals', level=l1_f1)
        c2_l1 = Chapter.objects.create(name='Operating Systems', level=l1_f1)

        # Questions for Computer Fundamentals
        Question.objects.create(
            chapter=c1_l1,
            question_text="Which of the following is considered the brain of the computer?",
            option_a="Memory",
            option_b="Hard Drive",
            option_c="Central Processing Unit (CPU)",
            option_d="Motherboard",
            correct_answer='C',
            explanation="The CPU executes instructions and is considered the brain of the computer."
        )
        Question.objects.create(
            chapter=c1_l1,
            question_text="1 Byte is equal to how many bits?",
            option_a="4 bits",
            option_b="8 bits",
            option_c="16 bits",
            option_d="32 bits",
            correct_answer='B',
            explanation="A byte is a unit of digital data that typically consists of eight bits."
        )

        # Questions for Operating Systems
        Question.objects.create(
            chapter=c2_l1,
            question_text="Which of the following is not an Operating System?",
            option_a="Windows 11",
            option_b="Linux",
            option_c="Oracle",
            option_d="macOS",
            correct_answer='C',
            explanation="Oracle is primarily a relational database management system, not an OS."
        )

        # Few more questions for Level 5
        c1_l2 = Chapter.objects.create(name='Computer Networks', level=l2_f1)
        Question.objects.create(
            chapter=c1_l2,
            question_text="What does IP stand for?",
            option_a="Internet Provider",
            option_b="Internet Protocol",
            option_c="Internal Procedure",
            option_d="Intranet Protocol",
            correct_answer='B',
            explanation="IP stands for Internet Protocol, which governs the format of sent data."
        )

        # Faculty 2: Section Officer
        f2 = Faculty.objects.create(name='Section Officer')
        l1_f2 = Level.objects.create(name='Level 6', faculty=f2)
        c1_f2 = Chapter.objects.create(name='General Knowledge', level=l1_f2)

        Question.objects.create(
            chapter=c1_f2,
            question_text="What is the capital of Nepal?",
            option_a="Pokhara",
            option_b="Lalitpur",
            option_c="Kathmandu",
            option_d="Bhaktapur",
            correct_answer='C',
            explanation="Kathmandu is the capital city of Nepal."
        )

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database!'))
