from datetime import date, timedelta
import json
import os


def load_profile():
    try:
        with open("profile.json", "r") as f:
            profile = json.load(f)

        if isinstance(profile, dict):
            return profile

        return {}

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


FILE_NAME = "skills.json"
PROFILE_FILE ="student_profile.json"

#==============================
# ENGINEERING SKILL ROADMAP
#===============================

SKILL_ROADMAP = {

    "Computer Science Engineering (CSE)": {

        "First": {
            "Technical": [
                "C Programming",
                "Python Programming",
                "Engineering Mathematics",
                "Problem Solving",
                "Git and GitHub"
            ],
            "Core Concepts": [
                "Problem Solving",
                "Computer Fundamentals",
                "Basic Mathematics",
                "Git and GitHub"
            ],
            "Professional": [
                "Communication Skills",
                "English Proficiency",
                "Presentation Skills",
                "Time Management"
            ]
        },

        "Second": {
            "Technical": [
                "C++ Programming",
                "Data Structures and Algorithms",
                "Object Oriented Programming",
                "Database Management Systems",
                "SQL",
                "Operating Systems"
            ],
            "Core Concepts": [
                "Database Management Systems",
                "Operating Systems",
                "Computer Organization",
                "Discrete Mathematics"
            ],
            "Professional": [
                "Logical Reasoning",
                "Teamwork",
                "Technical Documentation"
            ]
        },

        "Third": {
            "Technical": [
                "Web Development",
                "Computer Networks",
                "Software Engineering",
                "API Development",
                "Backend Development",
                "Software Testing"
            ],
            "Core Concepts": [
                "Computer Networks",
                "Software Engineering",
                "Web Development",
                "System Design Fundamentals"
            ],
            "Professional": [
                "Technical Presentation",
                "Project Management",
                "Problem Solving"
            ]
        },

        "Fourth": {
            "Technical": [
                "System Design Fundamentals",
                "Cloud Computing Fundamentals",
                "Advanced Software Projects",
                "Cybersecurity Fundamentals",
                "Software Deployment"
            ], "Development": [
                "Full Stack Development",
                "Cloud Computing",
                "Software Testing",
                "Deployment"
            ],
            "Professional": [
                "Resume Building",
                "Interview Preparation",
                "Group Discussion",
                "Professional Communication"
            ]
        }
    },

    "Computer Science Engineering (AI & ML)": {

        "First": {
            "Technical": [
                "Python Programming",
                "C Programming",
                "Problem Solving",
                "Git and GitHub"
            ],"Mathematics": [
                "Linear Algebra",
                "Calculus",
                "Probability Basics"
            ],
            "Professional": [
                "Communication Skills",
                "English Proficiency",
                "Presentation Skills",
                "Time Management"
            ]
        },

        "Second": {
            "Programming": [
                "Advanced Python",
                "Object Oriented Programming",
                "SQL"
            ],
            "AI Foundations": [
                "NumPy",
                "Pandas",
                "Data Visualization",
                "Statistics"
            ],
            "Core Concepts": [
                "Data Structures",
                "Database Management Systems",
                "Operating Systems"
            ]
        },

        "Third": {
            "Machine Learning": [
                "Supervised Learning",
                "Unsupervised Learning",
                "Scikit-learn",
                "Feature Engineering"
            ],
            "Deep Learning": [
                "Neural Networks",
                "TensorFlow or PyTorch",
                "Deep Learning Fundamentals"
            ],
            "Practical Skills": [
                "Exploratory Data Analysis",
                "Model Evaluation",
                "API Development"
            ]
        },

        "Fourth": {
            "Advanced AI": [
                "Natural Language Processing",
                "Computer Vision",
                "Generative AI Fundamentals",
                "Large Language Models"
            ],
            "Deployment": [
                "Model Deployment",
                "MLOps Fundamentals",
                "Cloud Computing"
            ],
            "Career Skills": [
                "AI Project Development",
                "Technical Interview Preparation",
                "Resume Building",
                "Portfolio Development"
            ]
        }
    }
}

# Additional career-based skills

CAREER_SKILLS = {

    "job": [
        "Aptitude Preparation",
        "Technical Interview Preparation",
        "Resume Building",
        "Coding Practice"
    ],

    "higher studies": [
        "Research Methodology",
        "Advanced Mathematics",
        "Academic Writing",
        "Research Paper Reading"
    ],

    "startup": [
        "Entrepreneurship Fundamentals",
        "Product Development",
        "Business Communication",
        "Project Planning"
    ]
}



def load_skills():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_skills(skills):
    with open(FILE_NAME, "w") as file:
        json.dump(skills, file, indent=4)

def duplicate_skills(skills, skill_name):
    for skill in skills:
        existing_name = skill.get("name").strip().lower()

        if existing_name == skill_name.strip().lower():
            return True
    return False

def add_skills(skills):

    name = input("Enter skill name: ").strip()

    if not name:
        print("Skill name cannot be empty.")
        return

    if duplicate_skills(skills, name):
        print("This skill already exists!")
        return

    academic_year = input("Enter Academic Year: ").strip()

    if not academic_year:
        print("Academic Year cannot be empty.")
        return

    skill = {
        "name": name,
        "category": "Programming",
        "academic_year": academic_year,
        "status": "Not Started",
        "progress": 0,
        "records": {}
    }

    skills.append(skill)

    print("Skill added successfully!")

    if not name:
        print("Skill name cannot be empty.")
        return

    academic_year = input("Enter Academic Year: ").strip()

    skill = {
        "name": name,
        "category": "Programming",
        "academic_year": academic_year,
        "status": "Not Started",
        "progress": 0,
        "records": {}
    }

    skills.append(skill)

    save_skills(skills)

    print("Skill added successfully!")

#==========================
#  ACADEMIC SKILL ROADMAP
#==========================

def show_roadmap(skills):

    print("\n=====ENGINEERING SKILL ROADMAP=====")


def show_roadmap(skills):

    profile = load_profile()

    if not profile:
        print("\nPlease create your student profile first.")
        return

    branch = profile.get("branch", "")
    academic_year = profile.get(
        "academic_year",
        profile.get("Academic_year", "First")
    )

    career_goal = profile.get(
        "career_goal",
        profile.get("goal", "")
    ).strip().lower()

    # Support older profile branch names
    branch_aliases = {
        "Computer Science": "Computer Science Engineering (CSE)",
        "Artificial Intelligence": "Computer Science Engineering (AI & ML)",
        "Machine Learning": "Computer Science Engineering (AI & ML)"
    }

    branch = branch_aliases.get(branch, branch)

    # Support First Year and First formats
    academic_year = academic_year.replace(" Year", "").strip()

    if branch not in SKILL_ROADMAP:
        print("\nBranch not supported.")
        print("Please update your profile to CSE or CSE (AI & ML).")
        return

    if academic_year not in [
        "First", "Second", "Third", "Fourth"
    ]:
        print("\nInvalid academic year in student profile.")
        return

    print("\n" + "=" * 55)
    print("          FOUR-YEAR ACADEMIC SKILL ROADMAP")
    print("=" * 55)

    print(f"\nStudent: {profile.get('name', 'Student')}")
    print(f"Branch: {branch}")
    print(f"Current Academic Year: {academic_year} Year")
    print(f"Career Goal: {career_goal.title() or 'Not selected'}")

    completed_count = 0
    total_count = 0

    for year, categories in SKILL_ROADMAP[branch].items():

        is_current = year == academic_year

        print("\n" + "-" * 55)

        if is_current:
            print(f">>> {year.upper()} YEAR - CURRENT YEAR <<<")
        else:
            print(f"      {year.upper()} YEAR")

        print("-" * 55)

        for category, skill_list in categories.items():

            print(f"\n[{category.upper()} SKILLS]")

            for skill_name in skill_list:

                matching_skill = next(
                    (
                        s for s in skills
                        if s.get("name", "").lower()
                        == skill_name.lower()
                    ),
                    None
                )

                if matching_skill:
                    progress = matching_skill.get("progress", 0)
                    status = matching_skill.get(
                        "status", "Not Started"
                    )
                else:
                    progress = 0
                    status = "Not Added"

                total_count += 1

                if progress >= 100:
                    completed_count += 1

                marker = "✓" if progress >= 100 else " "

                print(
                    f" {marker} {skill_name}"
                    f" | {progress}% | {status}"
                )

    # Career recommendations

    print("\n" + "=" * 55)
    print("          CAREER-BASED RECOMMENDATIONS")
    print("=" * 55)

    career_recommendations = CAREER_SKILLS.get(
        career_goal, []
    )

    if career_recommendations:
        for i, skill in enumerate(
            career_recommendations, start=1
        ):
            print(f"{i}. {skill}")
    else:
        print("Select Job, Higher Studies or Startup")
        print("in your student profile for career recommendations.")

    print("\n" + "=" * 55)
    print("              ROADMAP SUMMARY")
    print("=" * 55)

    print(f"Total Roadmap Skills: {total_count}")
    print(f"Completed Skills: {completed_count}")

    percentage = (
        round(completed_count / total_count * 100)
        if total_count else 0
    )

    print(f"Completed Roadmap Skills: {percentage}%")
    print("=" * 55)

def calculate_streak(skill):
    records = skill["records"]

    if not records:
        return 0

    streak = 0
    current_date = date.today()

    while records.get(str(current_date)) == "completed":
        streak += 1
        current_date -= timedelta(days=1)

    return streak


def view_skills(skills):

    print("\n" + "=" * 50)
    print("              MY SKILLS")
    print("=" * 50)

    if not skills:
        print("\nNo skills added yet.")
        return

    for i, skill in enumerate(skills, start=1):

        if isinstance(skill, dict):

            name = skill.get("name", "Unnamed Skill")
            category = skill.get("category", "General")
            status = skill.get("status", "Not Started")
            progress = skill.get("progress", 0)

            print(
                f"{i}. {name} | {category} | "
                f"{status} | Progress: {progress}%"
            )

        else:
            print(f"{i}. {skill}")

    print("=" * 50)


def complete_skill(skills):
    view_skills(skills)

    if not skills:
        return

    try:
        choice = int(input("\nEnter skill number to complete: "))

        if 1 <= choice <= len(skills):
            today = str(date.today())
            skill = skills[choice - 1]

            if skill["records"].get(today) == "completed":
                print("You already completed this skill today!")
            else:
                skill["records"][today] = "completed"
                save_skills(skills)

                print("Skill completed! ✓")

        else:
            print("Invalid skill number.")

    except ValueError:
        print("Please enter a valid number.")

def update_skill_progress(skills):
    view_skills(skills)
    if not skills:
        return

    try:
        choice = int(input("\nEnter skill number to update: "))

        if not 1 <= choice <= len(skills):
            print("Invalid skill number.")
            return

        skill = skills[choice - 1]

        progress = int(input("\nEnter progress (0-100): "))

        if not 0 <= progress <= 100:
            print("Invalid progress number.")
            return

        skill["progress"] = progress

        if progress == 0:
            skill["status"] = "Not Started"

        elif progress == 100:
            skill["status"] = "Completed"

        else:
            skill["status"] = "In Progress"

        save_skills(skills)

        print("\nSkill Progress Updated Successfully!")
        print(f"\nskill name: {skill['name']}")
        print(f"\nSkill Progress: {progress}%")
        print(f"\nSkill Status: {skill['status']}")

    except ValueError:
        print("Please enter a valid number.")


def skill_history(skills):
    if not skills:
        print("No skills added yet.")
        return

    view_skills(skills)

    try:
        choice = int(input("\nEnter skill number to view history: "))

        if 1 <= choice <= len(skills):
            skill = skills[choice - 1]

            print("\n==============================")
            print("       SKILL HISTORY")
            print("==============================")
            print(f"\n{skill['name']}\n")

            if not skill["records"]:
                print("No history yet.")
                return

            for record_date, status in sorted(
                skill["records"].items(),
                reverse=True
            ):
                if status == "completed":
                    print(f"{record_date}  ✓ Completed")
                else:
                    print(f"{record_date}  ✗ Missed")

        else:
            print("Invalid skill number.")

    except ValueError:
        print("Please enter a valid number.")


def edit_skill(skills):
    view_skills(skills)

    if not skills:
        return

    try:
        choice = int(input("\nEnter skill number to edit: "))

        if 1 <= choice <= len(skills):
            new_name = input("Enter new skill name: ").strip()

            if new_name:
                skills[choice - 1]["name"] = new_name
                save_skills(skills)

                print("Skill updated successfully!")
            else:
                print("Skill name cannot be empty.")

        else:
            print("Invalid skill number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_skill(skills):
    view_skills(skills)

    if not skills:
        return

    try:
        choice = int(input("\nEnter skill number to delete: "))

        if 1 <= choice <= len(skills):
            deleted = skills.pop(choice - 1)

            save_skills(skills)

            print(f"'{deleted['name']}' deleted successfully!")

        else:
            print("Invalid skill number.")

    except ValueError:
        print("Please enter a valid number.")

def show_performance(skills):

    print("\n" + "="* 50)
    print("Skill Performance")
    print("="* 50)

    if not skills:
        print("No skills added yet.")
        return

    total_progress = 0

    for skill in skills:
        progress = skill.get("progress", 0)
        total_progress += progress

    overall_progress = int(total_progress / len(skills))

    #IDENTIFY PERFORMANCE LEVEL

    if overall_progress >=80:
        performance = "Excellent"

    elif overall_progress >=60:
        performance = "Very Good"

    elif overall_progress >=40:
        performance = "Good"

    elif overall_progress >=20:
        performance = "Developing"

    else:
        performance = "Not enough progress"

    print(f"\nOverall Skill Performance: {overall_progress}%")
    print(f"\nPerformance Level: {performance}")

    # Find strongest skill
    strongest_skill = max(
        skills,
        key=lambda skill: skill.get("progress", 0)
    )

    print("\n STRONGEST SKILL PERFORMANCE")
    print("=" * 50)
    print(strongest_skill)


    print(
        f"{strongest_skill.get('name', 'Unknown')} "
        f"({strongest_skill.get('progress', 0)}%)"
    )

    attention_skills = [
        skill for skill in skills
        if skill.get("progress", 0) < 30
    ]

    print("\n ATTENTION SKILL PERFORMANCE")
    print("=" * 50)

    if attention_skills:
        for skill in attention_skills[:5]:
            print(f"-{skill.get('name', 'Unknown')} "
                  f"({skill.get('progress', 0)}%)\n")

    else:
        print("No attention skills found.")

    print("\nPERSONAL SKILL PERFORMANCE")
    print("-" * 50)

    if overall_progress >=80:
        print("Excellent progress ! Keep developing advanced skills")

    elif overall_progress >=40:
        print("Very Good progress ! Keep developing advanced skills")

    elif attention_skills:
        lowest_skill = min(
            attention_skills,
            key=lambda skill: skill.get("progress", 0)
        )

        print(
            f"Focus on {lowest_skill.get('name', 'your next skill')}."
        )
        print("Set a small learning goal and update your progress.")

    else:
        print("Choose a skill and start learning today.")

    print("\n" + "=" * 50)
    print("       END OF PERFORMANCE ANALYSIS")
    print("=" * 50)


def show_dashboard(skills):
    print("\n" + "=" * 45)
    print("             ENGINEERING SKILL TRACKER")
    print("                    DASHBOARD")
    print("=" * 45)

    if not skills:
        print("\nNo skills added yet.")
        return

    today = str(date.today())

    # Basic statistics
    total_skills = len(skills)
    completed_skills = 0
    in_progress_skills = 0
    not_started_skills = 0

    total_progress = 0
    completed_today = 0
    total_completions = 0
    best_streak = 0

    # Calculate statistics
    for skill in skills:
        progress = skill.get("progress", 0)
        records = skill.get("records", {})

        total_progress += progress

        # Count skill status
        if progress == 100:
            completed_skills += 1
        elif progress > 0:
            in_progress_skills += 1
        else:
            not_started_skills += 1

        # Count today's completed records
        if records.get(today) == "completed":
            completed_today += 1

        # Count all completed records
        for status in records.values():
            if status == "completed":
                total_completions += 1

        # Calculate best streak
        streak = calculate_streak(skill)

        if streak > best_streak:
            best_streak = streak

    # Overall progress
    overall_progress = int(total_progress / total_skills)

    # Display summary
    print("\n                    OVERVIEW")
    print("-" * 45)

    print(f"Total Skills          : {total_skills}")
    print(f"Completed Skills      : {completed_skills}")
    print(f"In-Progress Skills    : {in_progress_skills}")
    print(f"Not Started Skills    : {not_started_skills}")

    print("\n                 OVERALL PROGRESS")
    print("-" * 45)

    bar_length = 40
    filled = int(bar_length * overall_progress / 100)
    bar = "#" * filled + "-" * (bar_length - filled)

    print(f"\n[{bar}] {overall_progress}%")

    # Daily activity
    print("\n                 DAILY ACTIVITY")
    print("-" * 45)

    print(f"Today's Date          : {today}")
    print(f"Completed Today       : {completed_today}")
    print(f"Total Completions     : {total_completions}")
    print(f"Best Streak           : {best_streak} days")


    # Individual skill progress
    print("\n" + "=" * 45)
    print("             INDIVIDUAL SKILL PROGRESS")
    print("=" * 45)

    for skill in skills:
        name = skill.get("name", "Unnamed Skill")
        progress = skill.get("progress", 0)

        # Determine skill status
        if progress >= 100:
            status = "COMPLETED"
        elif progress > 0:
            status = "IN PROGRESS"
        else:
            status = "NOT STARTED"

        # Create progress bar
        bar_length = 30
        filled = int(bar_length * progress / 100)
        bar = "#" * filled + "-" * (bar_length - filled)

        print(f"\nSkill  : {name}")
        print(f"Status : {status}")
        print(f"Progress: [{bar}] {progress}%")

    print("\n" + "=" * 45)
    print("             END OF DASHBOARD")
    print("=" * 45)

    show_performance(skills)

def smart_suggestions(skills):

    print("\n" + "=" * 50)
    print("         SMART LEARNING SUGGESTIONS")
    print("=" * 50)

    if not skills:
        print("\nAdd some skills to receive suggestions.")
        return

    not_started = []
    in_progress = []
    completed = []

    for skill in skills:
        name = skill.get("name", "Unnamed Skill")
        progress = skill.get("progress", 0)

        if progress >= 100:
            completed.append(name)

        elif progress > 0:
            in_progress.append((name, progress))

        else:
            not_started.append(name)

    print("\nYOUR LEARNING SUGGESTIONS")
    print("=" * 50)

    print(f"Completed Skills          : {len(completed)}")
    print(f"In-Progress Skills    : {len(in_progress)}")
    print(f"Not Started Skills    : {len(not_started)}")

    print("\nYOUR SUGGESTIONS")
    print("=" * 50)

    if in_progress:
        in_progress.sort(key=lambda item: item[1])
        name, progress = in_progress[0]

        print(f"1. Focus on improving {name}.")
        print(f"   Current progress: {progress}%")

    if not_started:
        print(f"2. Consider starting {not_started[0]}.")

    if completed:
        print(f"3. Great work! You completed {len(completed)} skills.")

    if not in_progress and not not_started:
        print("Excellent! All your skills are completed.")

    print("\n" + "=" * 50)

def student_profile(skills):

    profile = load_profile()

    print("\n=== STUDENT PROFILE ===")

    name = input("\nEnter student name: ").strip()

    if not name:
        name = profile.get("name", "Student")

    # Branch selection
    branch_options = [
        "Computer Science Engineering (CSE)",
        "Computer Science Engineering (AI & ML)"
    ]

    print("\nEngineering Branches:")

    for i, branch_name in enumerate(branch_options, start=1):
        print(f"{i}. {branch_name}")

    try:
        choice = int(input("\nSelect branch choice: "))

        if 1 <= choice <= len(branch_options):
            branch = branch_options[choice - 1]
        else:
            print("Invalid choice.")
            return

    except ValueError:
        print("Please enter a valid choice.")
        return

    # Academic year selection
    year_options = ["First", "Second", "Third", "Fourth"]

    print("\nAcademic Years:")

    for i, year_name in enumerate(year_options, start=1):
        print(f"{i}. {year_name} Year")

    try:
        year_choice = int(input("\nSelect academic year: "))

        if 1 <= year_choice <= len(year_options):
            academic_year = year_options[year_choice - 1]
        else:
            print("Invalid choice.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    # Career goal selection
    goal_options = ["job", "higher studies", "startup"]

    print("\nCareer Goals:")

    for i, goal_name in enumerate(goal_options, start=1):
        print(f"{i}. {goal_name.title()}")

    try:
        goal_choice = int(input("\nSelect career goal: "))

        if 1 <= goal_choice <= len(goal_options):
            goal = goal_options[goal_choice - 1]
        else:
            print("Invalid choice.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    # Create and save profile
    profile = {
        "name": name,
        "branch": branch,
        "academic_year": academic_year,
        "career_goal": goal
    }

    save_profile(profile)

    print("\nUpdated Student Profile:")
    print(json.dumps(profile, indent=4))


def recommend_skills(skills):

    profile = load_profile()

    if not profile:
        print("\nProfile not found. Create your profile first.")
        return

    branch = profile.get("branch", "").strip()

    year = profile.get(
        "academic_year",
        profile.get("Academic_year", "")
    ).strip()

    goal = profile.get(
        "career_goal",
        profile.get("goal", "")
    ).strip().lower()

    # Normalize branch names
    branch_aliases = {
        "Computer Science": "Computer Science Engineering (CSE)",
        "Artificial Intelligence": "Computer Science Engineering (AI & ML)",
        "Machine Learning": "Computer Science Engineering (AI & ML)"
    }

    branch = branch_aliases.get(branch, branch)

    # Normalize academic year
    year = year.replace(" Year", "").strip().title()

    # Validate branch
    if branch not in SKILL_ROADMAP:
        print("\nInvalid branch choice:", branch)
        return

    # Validate year
    if year not in SKILL_ROADMAP[branch]:
        print("\nInvalid academic year:", year)
        return

    recommended_skills = []

    # Get technical and professional recommendations
    for category, skill_list in SKILL_ROADMAP[branch][year].items():

        for skill_name in skill_list:

            recommended_skills.append({
                "name": skill_name,
                "category": category,
                "year": year,
                "status": "Not Started",
                "progress": 0
            })

    # Add career recommendations
    career_recommendations = CAREER_SKILLS.get(goal, [])

    for skill_name in career_recommendations:

        recommended_skills.append({
            "name": skill_name,
            "category": "Career Preparation",
            "year": year,
            "status": "Not Started",
            "progress": 0
        })

    # Display recommendations
    print("\n" + "=" * 50)
    print("       SMART SKILL RECOMMENDATIONS")
    print("=" * 50)

    print(f"\nStudent: {profile.get('name', 'Student')}")
    print(f"Branch: {branch}")
    print(f"Academic Year: {year}")
    print(f"Career Goal: {goal.title()}")

    print("\nRecommended Skills:")

    for i, skill in enumerate(recommended_skills, start=1):

        existing = next(
            (
                s for s in skills
                if s.get("name", "").lower() == skill["name"].lower()
            ),
            None
        )

        status = (
            existing.get("status", "Not Started")
            if existing else "Not Added"
        )

        print(
            f"{i}. {skill['name']} "
            f"| {skill['category']} "
            f"| {status}"
        )

    print("\n" + "=" * 50)
    print("SKILL SELECTION")
    print("=" * 50)

    print("Enter skill numbers separated by commas.")
    print("Example: 1, 3, 5, 7")
    print("Enter 0 to return to main menu.")

    choice = input("\nSelect skills: ").strip()

    if choice == "0":
        print("\nReturning to main menu.")
        return

    try:
        selected_numbers = [
            int(number.strip())
            for number in choice.split(",")
        ]

        # Validate selections
        if not selected_numbers:
            print("No skills selected.")
            return

        if any(
                number < 1 or number > len(recommended_skills)
                for number in selected_numbers
        ):
            print("Invalid skill number. Please try again.")
            return

        # Remove repeated selections
        selected_numbers = list(dict.fromkeys(selected_numbers))

        existing_names = {
            s.get("name", "").strip().lower()
            for s in skills
        }

        added_count = 0
        skipped_count = 0

        for number in selected_numbers:

            skill = recommended_skills[number - 1]
            skill_name = skill["name"]

            if skill_name.strip().lower() not in existing_names:

                skills.append({
                    "name": skill_name,
                    "category": skill["category"],
                    "academic_year": skill["year"],
                    "status": "Not Started",
                    "progress": 0,
                    "records": {}
                })

                existing_names.add(skill_name.strip().lower())
                added_count += 1

            else:
                skipped_count += 1

        save_skills(skills)

        print("\n" + "=" * 40)
        print("       SELECTION SUMMARY")
        print("=" * 40)

        print(f"Skills selected: {len(selected_numbers)}")
        print(f"New skills added: {added_count}")
        print(f"Already existing: {skipped_count}")

        print("\nSkills saved successfully!")

    except ValueError:
        print("\nInvalid input.")
        print("Please enter numbers separated by commas.")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        added_count = 0

        existing_names = {
            s.get("name", "").lower()
            for s in skills
        }

        for skill in recommended_skills:

            if skill["name"].lower() not in existing_names:

                skills.append({
                    "name": skill["name"],
                    "category": skill["category"],
                    "academic_year": skill["year"],
                    "status": "Not Started",
                    "progress": 0,
                    "records": {}
                })

                existing_names.add(skill["name"].lower())
                added_count += 1

        save_skills(skills)

        print(
            f"\nSuccessfully added {added_count} new skills!"
        )

    else:
        print("\nReturning to main menu.")

def save_profile():
    try:
        with open("profile.json", "w") as f:
            json.dump(profile, f, indent=4)
        print("Profile saved successfully!")

    except OSError as e:
        print("Error while saving profile.")


def save_profile(profile):
    try:
        with open("profile.json", "w") as f:
            json.dump(profile, f, indent=4)

        print("\nProfile saved successfully!")

    except OSError as e:
        print(f"Error while saving profile: {e}")


def main():
    skills = load_skills()
    smart_suggestions(skills)

    while True:
        print("\n==============================")
        print("       ENGINEERING SKILL TRACKER")
        print("==============================")
        print("1. Add Skill")
        print("2. View Skills")
        print("3. Complete Skill")
        print("4. Edit Skill")
        print("5. Delete Skill")
        print("6. Skill History")
        print("7. Dashboard")
        print("8. Academic Skill Roadmap")
        print("9. Student Profile")
        print("10. Exit")
        print("11. Smart Skill Recommendation")
        print("12. Update Skills Progress")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_skills(skills)

        elif choice == "2":
            view_skills(skills)

        elif choice == "3":
            complete_skill(skills)

        elif choice == "4":
            edit_skill(skills)

        elif choice == "5":
            delete_skill(skills)

        elif choice == "6":
            skill_history(skills)

        elif choice == "7":
            show_dashboard(skills)

        elif choice == "8":
            show_roadmap(skills)

        elif choice == "9":
            student_profile(skills)

        elif choice == "10":
            print("Thank you for using this skill.")

        elif choice == "11":
            recommend_skills(skills)

        elif choice == "12":
            update_skill_progress(skills)

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
