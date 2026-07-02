import os
import re
import glob

def clean_files():
    # Find all python files in practice-problems
    for path in glob.glob('practice-problems/**/*.py', recursive=True):
        if 'env' in path or '.venv' in path: continue
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # If it starts with the triple quotes comment block I added, remove it.
        if content.startswith('"""\n'):
            end_idx = content.find('"""\n\n', 4)
            if end_idx != -1:
                content = content[end_idx + 5:]
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)

def process_handbook():
    with open('handbook.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()

    state = None
    current_chapter = None
    current_project = None
    current_problem = None
    problem_text = []

    def save_problem():
        if state == 'CHAPTER' and current_chapter is not None and current_problem is not None and problem_text:
            text = ''.join(problem_text).strip()
            if not text: return
            chapter_dir = f"practice-problems/chapter{current_chapter:02d}"
            pr_file = os.path.join(chapter_dir, f"pr{current_problem:02d}.py")
            if os.path.exists(pr_file):
                with open(pr_file, 'r', encoding='utf-8') as pf:
                    content = pf.read()
                
                comment = f'"""\n{text}\n"""\n\n'
                with open(pr_file, 'w', encoding='utf-8') as pf:
                    pf.write(comment + content)
                print(f"Updated {pr_file}")
            else:
                print(f"File not found: {pr_file}")
            problem_text.clear()

    def save_project():
        if state == 'PROJECT' and current_project is not None and problem_text:
            text = ''.join(problem_text).strip()
            if not text: return
            project_dir = f"practice-problems/project{current_project:02d}"
            pr_file = os.path.join(project_dir, "main.py")
            if os.path.exists(pr_file):
                with open(pr_file, 'r', encoding='utf-8') as pf:
                    content = pf.read()
                comment = f'"""\n{text}\n"""\n\n'
                with open(pr_file, 'w', encoding='utf-8') as pf:
                    pf.write(comment + content)
                print(f"Updated {pr_file}")
            else:
                print(f"File not found: {pr_file}")
            problem_text.clear()

    for line in lines:
        chapter_match = re.match(r'^\fCHAPTER\s+(\d+)\s+[-–]\s+PRACTICE SET\b', line, re.IGNORECASE)
        project_match = re.match(r'^\f(?:MEGA\s+)?PROJECT\s+(\d+)\b', line, re.IGNORECASE)
        main_chapter_match = re.match(r'^\fCHAPTER\s+(\d+)\b', line, re.IGNORECASE)

        if chapter_match:
            save_problem()
            save_project()
            state = 'CHAPTER'
            current_chapter = int(chapter_match.group(1))
            current_problem = None
            problem_text.clear()
            continue
        elif project_match:
            save_problem()
            save_project()
            state = 'PROJECT'
            current_project = int(project_match.group(1))
            current_problem = None
            problem_text.clear()
            title = re.sub(r'^\f', '', line).strip()
            problem_text.append(title + "\n")
            continue
        
        # Stop collecting when we hit a main chapter that is NOT a practice set
        if main_chapter_match and not chapter_match:
            save_problem()
            save_project()
            state = None
            continue

        if state == 'CHAPTER':
            prob_match = re.match(r'^(\d+)\.\s+(.*)', line)
            if prob_match:
                save_problem()
                current_problem = int(prob_match.group(1))
                problem_text.append(prob_match.group(2) + "\n")
            elif current_problem is not None:
                if not re.match(r'^\s*\d+\s*$', line): # ignore page numbers
                    problem_text.append(line)
        elif state == 'PROJECT':
            if not re.match(r'^\s*\d+\s*$', line):
                problem_text.append(line)

    # Save the last one
    save_problem()
    save_project()

if __name__ == "__main__":
    clean_files()
    process_handbook()
