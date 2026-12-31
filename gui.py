
import tkinter as tk
from tkinter import ttk, messagebox
import main as tracker


BG = "#101827"
PANEL = "#182438"
CARD = "#202F45"
ACCENT = "#4F8CFF"
TEXT = "#F1F5F9"
MUTED = "#A7B4C8"

GREEN = "#35C98A"


skills = tracker.load_skills()
profile = tracker.load_profile()


def save_data():
    tracker.save_skills(skills)


def refresh_dashboard():
    for item in skill_tree.get_children():
        skill_tree.delete(item)

    total = len(skills)
    completed = sum(
        1 for s in skills
        if s.get("status", "").lower() == "completed"
    )

    progress_values = [
        float(s.get("progress", 0))
        for s in skills
    ]
    average = (
        sum(progress_values) / total
        if total else 0
    )

    total_label.config(text=str(total))
    completed_label.config(text=str(completed))
    progress_label.config(text=f"{average:.1f}%")

    for index, skill in enumerate(skills):
        skill_tree.insert(
            "",
            "end",
            iid=str(index),
            values=(
                skill.get("name", ""),
                skill.get("category", ""),
                skill.get("academic_year", ""),
                skill.get("status", "Not Started"),
                f"{skill.get('progress', 0)}%"
            )
        )


def selected_index():
    selected = skill_tree.selection()
    if not selected:
        messagebox.showwarning(
            "Select Skill",
            "Please select a skill first."
        )
        return None
    return int(selected[0])


def add_skill():
    skill_form("Add Skill")


def edit_skill():
    index = selected_index()
    if index is None:
        return
    skill_form("Edit Skill", index)


def skill_form(title, index=None):
    window = tk.Toplevel(root)
    window.title(title)
    window.geometry("420x500")
    window.configure(bg=PANEL)
    window.resizable(False, False)

    old = skills[index] if index is not None else {}

    tk.Label(
        window, text=title,
        bg=PANEL, fg=TEXT,
        font=("Arial", 18, "bold")
    ).pack(pady=18)

    fields = {}

    def add_entry(label, default=""):
        tk.Label(
            window, text=label,
            bg=PANEL, fg=MUTED
        ).pack(anchor="w", padx=35, pady=(8, 2))

        entry = tk.Entry(
            window, font=("Arial", 11),
            bg=BG, fg=TEXT,
            insertbackground=TEXT,
            relief="flat"
        )
        entry.pack(fill="x", padx=35, ipady=8)
        entry.insert(0, str(default))
        fields[label] = entry

    add_entry("Skill Name", old.get("name", ""))
    add_entry("Category", old.get("category", ""))
    add_entry("Academic Year", old.get("academic_year", "First"))
    add_entry("Progress (0-100)", old.get("progress", 0))

    tk.Label(
        window, text="Status",
        bg=PANEL, fg=MUTED
    ).pack(anchor="w", padx=35, pady=(8, 2))

    status_var = tk.StringVar(
        value=old.get("status", "Not Started")
    )
    status_box = ttk.Combobox(
        window,
        textvariable=status_var,
        values=["Not Started", "In Progress", "Completed"],
        state="readonly"
    )
    status_box.pack(fill="x", padx=35)

    def save_skill():
        name = fields["Skill Name"].get().strip()
        category = fields["Category"].get().strip()
        year = fields["Academic Year"].get().strip()

        if not name:
            messagebox.showerror(
                "Missing Name",
                "Please enter a skill name."
            )
            return

        try:
            progress = float(
                fields["Progress (0-100)"].get()
            )
            if not 0 <= progress <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Progress",
                "Progress must be between 0 and 100."
            )
            return

        status = status_var.get()

        if status == "Completed":
            progress = 100

        if index is None:
            new_skill = {
                "name": name,
                "category": category,
                "academic_year": year,
                "status": status,
                "progress": progress,
                "records": {}
            }
            skills.append(new_skill)
        else:
            skills[index].update({
                "name": name,
                "category": category,
                "academic_year": year,
                "status": status,
                "progress": progress
            })

        save_data()
        refresh_dashboard()
        window.destroy()

    tk.Button(
        window, text="Save Skill",
        command=save_skill,
        bg=ACCENT, fg="white",
        font=("Arial", 11, "bold"),
        relief="flat", cursor="hand2"
    ).pack(pady=25, ipadx=25, ipady=8)


def complete_skill():
    index = selected_index()
    if index is None:
        return

    skills[index]["status"] = "Completed"
    skills[index]["progress"] = 100
    save_data()
    refresh_dashboard()


def delete_skill():
    index = selected_index()
    if index is None:
        return

    confirm = messagebox.askyesno(
        "Delete Skill",
        "Are you sure you want to delete this skill?"
    )

    if confirm:
        skills.pop(index)
        save_data()
        refresh_dashboard()


def save_profile():
    profile["name"] = name_entry.get().strip()
    profile["branch"] = branch_box.get()
    profile["academic_year"] = year_box.get()
    profile["career_goal"] = goal_box.get()

    tracker.save_profile(profile)
    messagebox.showinfo(
        "Profile",
        "Profile saved successfully!"
    )


root = tk.Tk()
root.title("Engineering Student Skill Tracker")
root.geometry("1150x720")
root.minsize(950, 600)
root.configure(bg=BG)


style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background=PANEL,
    foreground=TEXT,
    fieldbackground=PANEL,
    rowheight=38,
    borderwidth=0
)
style.configure(
    "Treeview.Heading",
    background=CARD,
    foreground=TEXT,
    font=("Arial", 10, "bold")
)
style.map(
    "Treeview",
    background=[("selected", ACCENT)]
)


sidebar = tk.Frame(root, bg=PANEL, width=230)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="SKILL TRACKER",
    bg=PANEL, fg=TEXT,
    font=("Arial", 17, "bold")
).pack(pady=(35, 8))

tk.Label(
    sidebar,
    text="ENGINEERING STUDENT",
    bg=PANEL, fg=MUTED,
    font=("Arial", 9)
).pack(pady=(0, 35))


main_area = tk.Frame(root, bg=BG)
main_area.pack(
    side="right",
    fill="both",
    expand=True,
    padx=28,
    pady=25
)

tk.Label(
    main_area,
    text="Dashboard",
    bg=BG, fg=TEXT,
    font=("Arial", 25, "bold")
).pack(anchor="w")

tk.Label(
    main_area,
    text="Track your skills. Measure your progress. Build your future.",
    bg=BG, fg=MUTED,
    font=("Arial", 10)
).pack(anchor="w", pady=(5, 22))


cards = tk.Frame(main_area, bg=BG)
cards.pack(fill="x", pady=(0, 22))


def create_card(parent, title, value):
    card = tk.Frame(parent, bg=CARD, padx=20, pady=18)
    card.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        card, text=title,
        bg=CARD, fg=MUTED,
        font=("Arial", 10)
    ).pack(anchor="w")

    label = tk.Label(
        card, text=value,
        bg=CARD, fg=TEXT,
        font=("Arial", 23, "bold")
    )
    label.pack(anchor="w", pady=(8, 0))
    return label


total_label = create_card(cards, "TOTAL SKILLS", "0")
completed_label = create_card(cards, "COMPLETED", "0")
progress_label = create_card(cards, "AVERAGE PROGRESS", "0%")


tk.Label(
    main_area,
    text="Your Skills",
    bg=BG, fg=TEXT,
    font=("Arial", 16, "bold")
).pack(anchor="w", pady=(0, 12))


table_frame = tk.Frame(main_area, bg=PANEL)
table_frame.pack(fill="both", expand=True)

columns = (
    "name", "category", "year", "status", "progress"
)

skill_tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    selectmode="browse"
)

headings = {
    "name": "Skill Name",
    "category": "Category",
    "year": "Academic Year",
    "status": "Status",
    "progress": "Progress"
}

for column, heading in headings.items():
    skill_tree.heading(column, text=heading)
    skill_tree.column(column, width=130, anchor="center")

skill_tree.column("name", width=190, anchor="w")
skill_tree.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


actions = tk.Frame(main_area, bg=BG)
actions.pack(fill="x", pady=16)


def action_button(text, command, color=ACCENT):
    tk.Button(
        actions,
        text=text,
        command=command,
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        relief="flat",
        font=("Arial", 10, "bold"),
        cursor="hand2",
        padx=13,
        pady=10
    ).pack(side="left", padx=(0, 9))


action_button("+ Add Skill", add_skill)
action_button("Edit", edit_skill)
action_button("Complete", complete_skill, GREEN)
action_button("Delete", delete_skill, "#D9534F")


profile_frame = tk.LabelFrame(
    main_area,
    text=" Student Profile ",
    bg=BG,
    fg=TEXT,
    font=("Arial", 11, "bold"),
    padx=12,
    pady=12
)
profile_frame.pack(fill="x", pady=(4, 0))


tk.Label(
    profile_frame, text="Name",
    bg=BG, fg=MUTED
).grid(row=0, column=0, sticky="w", padx=5)

name_entry = tk.Entry(profile_frame, width=18)
name_entry.grid(row=1, column=0, padx=5, pady=5)
name_entry.insert(0, profile.get("name", ""))


def make_profile_box(label, values, key, default):
    tk.Label(
        profile_frame, text=label,
        bg=BG, fg=MUTED
    ).grid(row=0, column=key, sticky="w", padx=5)

    box = ttk.Combobox(
        profile_frame,
        values=values,
        state="readonly",
        width=25
    )
    box.grid(row=1, column=key, padx=5, pady=5)
    box.set(profile.get(label.lower().replace(" ", "_"), default))
    return box


branch_box = make_profile_box(
    "Branch",
    [
        "Computer Science Engineering",
        "Computer Science Engineering (AI & ML)"
    ],
    1,
    "Computer Science Engineering"
)

year_box = make_profile_box(
    "Academic Year",
    ["First", "Second", "Third", "Fourth"],
    2,
    "First"
)

goal_box = make_profile_box(
    "Career Goal",
    ["Job", "Higher Studies", "Startup"],
    3,
    "Job"
)

tk.Button(
    profile_frame,
    text="Save Profile",
    command=save_profile,
    bg=ACCENT,
    fg="white",
    relief="flat",
    padx=15,
    pady=7
).grid(row=1, column=4, padx=12)


refresh_dashboard()
root.mainloop()
