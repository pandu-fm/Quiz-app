import os
import django
import re
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from api.models import Faculty, Level, Chapter, Question

def process_file(file_path, level_name, chapter_name):
    print(f"Parsing {file_path} for all questions...")
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # --- STEP 1: Global Cleaning ---
    # Remove recurring headers and footers that split questions/options
    content = re.sub(r'Smart InfoTech\s*\[A Corner for Computer Learners\].*?Sample Questions: Spreadsheet \(Computer Operator\)', '', content, flags=re.DOTALL)
    content = re.sub(r'Smart InfoTech\s*Kirtipur, Kathmandu\s*facebook\.com/smartinfotechnepal\s*01-6924885', '', content, flags=re.DOTALL)
    content = re.sub(r'Smart InfoTech\s*\[A Corner for Computer Learners\].*?Sample Questions: Spreadsheet \(Computer Operator\)', '', content, flags=re.DOTALL) # Repeat for slightly different headers
    content = re.sub(r'', '', content) # Remove Form Feed characters (page breaks)

    # --- STEP 2: Extraction of Answer Key ---
    # Matches patterns like " 1 - B ", "1- B", "1 – b", "399 - A"
    answers = {}
    answer_matches = re.finditer(r'(?:\b|^|\n)(\d+)\s*[-–]\s*([a-dA-D])(?:\b|$|\s)', content)
    for m in answer_matches:
        answers[int(m.group(1))] = m.group(2).upper()
        
    print(f"Found {len(answers)} answers in text.")

    questions_data = {}
    
    # --- STEP 3: Split into Question Blocks ---
    # Split content by Question numbers "\n1. "
    # We use \n? to handle cases where the first question starts at the top
    blocks = re.split(r'\n(\d+)\.\s', "\n" + content)
    
    for i in range(1, len(blocks), 2):
        q_num = int(blocks[i])
        block = blocks[i+1].strip()
        
        # Strip trailing loose answer lists (e.g. 361 - d) and noise
        # These often appear at the end of a block before the next question number
        ans_block_match = re.search(r'\n\s*\d+\s*[-–]\s*[a-dA-D](?:\s|$)', '\n' + block)
        if ans_block_match:
            block = block[:ans_block_match.start()].strip()
            
        # Also clean up standard "ANSWER KEY:" headers if they remain
        if "ANSWER KEY:" in block:
            block = block.split("ANSWER KEY:")[0].strip()

        # --- STEP 4: Flexible Option Extraction ---
        # Look for a., b., c., d. anywhere in the block
        # The lookahead ensure we don't consume the next option label
        opt_matches = list(re.finditer(r'(?:\s|^)([a-d])\.\s+(.*?)(?=(?:\s[a-d]\.\s+|$))', block, re.DOTALL))
        
        options = {"A": "N/A", "B": "N/A", "C": "N/A", "D": "N/A"}
        first_opt_pos = len(block)
        
        for om in opt_matches:
            label = om.group(1).upper()
            val = om.group(2).strip()
            # Clean up page numbers or noise that leaked into options
            val = re.sub(r'\n+\d+\s*$', '', val).strip()
            options[label] = val
            if om.start() < first_opt_pos:
                first_opt_pos = om.start()

        # Question text is everything before the first option
        q_text = block[:first_opt_pos].strip()
        
        # Clean up headers that might still leak into beginning of q_text
        q_text = re.sub(r'^\d+\s*\n+', '', q_text).strip()
        
        ans = answers.get(q_num, "N/A")
        
        questions_data[q_num] = {
            "text": q_text,
            "A": options["A"],
            "B": options["B"],
            "C": options["C"],
            "D": options["D"],
            "answer": ans
        }
        
    print(f"Extracted {len(questions_data)} total valid questions.")

    faculty, _ = Faculty.objects.get_or_create(name="Computer Operator")
    level, _ = Level.objects.get_or_create(name=level_name, faculty=faculty)
    chapter, _ = Chapter.objects.get_or_create(name=chapter_name, level=level)
    
    Question.objects.filter(chapter=chapter).delete()
    
    created = 0
    for q_num, data in sorted(questions_data.items()):
        # We save even if it has N/A options, as long as it has an answer and text
        # This addresses "IF SKIPPED ALSO GIVE ANSWER"
        if data["answer"] in ["A", "B", "C", "D"] or data["text"]:
            Question.objects.create(
                chapter=chapter,
                question_text=data["text"] if data["text"] else f"[Question {q_num}]",
                option_a=data["A"],
                option_b=data["B"],
                option_c=data["C"],
                option_d=data["D"],
                correct_answer=data["answer"] if data["answer"] != "N/A" else "A", # Fallback for display
                explanation=f"Question {q_num} from PDF"
            )
            created += 1

    print(f"Successfully saved {created} questions to the database for {level_name}.")

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "spreadsheet":
        process_file("spreadsheet_mcqs.txt", "Spreadsheet Level", "Spreadsheet MCQs Extracted")
    elif len(sys.argv) > 1 and sys.argv[1] == "word":
        process_file("raw_mcqs.txt", "Word Processing Level", "Word Processing MCQs Extracted")
    else:
        print("Processing Word Processing Questions...")
        process_file("raw_mcqs.txt", "Word Processing Level", "Word Processing MCQs Extracted")
        print("\nProcessing Spreadsheet Questions...")
        process_file("spreadsheet_mcqs.txt", "Spreadsheet Level", "Spreadsheet MCQs Extracted")

if __name__ == "__main__":
    main()

