import random
import os
from datetime import datetime
import gradio as gr


# Initial student submissions
submissions = [
    {"student_id": "1001", "submitted_at": "10:45", "file_name": "assignment1.py"},
    {"student_id": "1002", "submitted_at": "09:15", "file_name": "assignment1.py"},
    {"student_id": "1003", "submitted_at": "11:30", "file_name": "assignment1.py"},
    {"student_id": "1004", "submitted_at": "08:20", "file_name": "assignment1.py"}
]


def merge_sort(arr, steps):

    # Base case
    if len(arr) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(arr) // 2

    steps.append({
        "action": "Split",
        "left": arr[:mid],
        "right": arr[mid:],
        "merged": []
    })

    # Recursively sort both halves
    left = merge_sort(arr[:mid], steps)
    right = merge_sort(arr[mid:], steps)

    merged = []
    i = 0
    j = 0

    # Compare submission times
    while i < len(left) and j < len(right):

        steps.append({
            "action": "Compare",
            "left": left[i:],
            "right": right[j:],
            "merged": merged.copy()
        })

        if left[i]["submitted_at"] <= right[j]["submitted_at"]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

        steps.append({
            "action": "Insert",
            "left": left[i:],
            "right": right[j:],
            "merged": merged.copy()
        })

    # Add remaining submissions
    merged.extend(left[i:])
    merged.extend(right[j:])

    steps.append({
        "action": "Merge",
        "left": [],
        "right": [],
        "merged": merged.copy()
    })

    return merged


def generate_submission(submissions):

    # Collect existing student IDs
    existing_ids = []

    for submission in submissions:
        existing_ids.append(submission["student_id"])

    # Generate a unique student ID
    student_id = 1001

    while str(student_id) in existing_ids:
        student_id += 1

    student_id = str(student_id)

    # Generate a random submission time
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)

    # Format the time as HH:MM
    submitted_at = f"{hour:02d}:{minute:02d}"

    # Create a new submission record
    submission = {
        "student_id": student_id,
        "submitted_at": submitted_at,
        "file_name": "assignment1.py"
    }

    return submission


def validate_submission(submission):

    # Check that the student ID is valid
    if not submission["student_id"].isdigit():
        return False, "Student ID must contain only numbers."

    # Check that the submission time is valid
    try:
        time = submission["submitted_at"]
        parsed_time = datetime.strptime(time, "%H:%M")

        if parsed_time.strftime("%H:%M") != time:
            return False, "Submission time must use HH:MM format."

    except ValueError:
        return False, "Invalid submission time. Use HH:MM format."

    # Check that the file name is not empty
    if not submission["file_name"].strip():
        return False, "File name cannot be empty."

    return True, "Valid submission."


def display_queue(submissions):

    rows = []

    for submission in submissions:
        rows.append([
            submission["student_id"],
            submission["submitted_at"],
            submission["file_name"]
        ])

    return rows


def draw_boxes(records, color, highlight=False):

    html = '<div style="display:flex; flex-wrap:wrap; gap:10px;">'

    for i, record in enumerate(records):

        box_color = color

        # Highlight the first submission during comparisons
        if highlight and i == 0:
            box_color = "#FACC15"

        html += f"""
        <div style="
            background-color:{box_color};
            color:black;
            padding:15px;
            border-radius:8px;
            text-align:center;
            min-width:90px;
        ">
            <b style="color:black;">{record['submitted_at']}</b><br>
            Student {record['student_id']}
        </div>
        """

    if len(records) == 0:
        html += "<p>Empty</p>"

    html += "</div>"

    return html


def display_step(steps, index):

    if len(steps) == 0:
        return "<p>No sorting steps available.</p>"

    step = steps[index]

    action = step["action"]
    left = step["left"]
    right = step["right"]
    merged = step["merged"]

    comparing = action == "Compare"

    html = f"<h2>Step {index + 1} of {len(steps)}</h2>"
    html += f"<h3>Action: {action}</h3>"

    # Explain the current action
    if action == "Split":
        html += "<p>Divide the list into two halves.</p>"

    elif action == "Compare":
        html += "<p>Compare the two highlighted submission times.</p>"

    elif action == "Insert":
        html += "<p>Move the earlier submission into the merged list.</p>"

    elif action == "Merge":
        html += "<p>The two sublists have been merged in chronological order.</p>"

    # Display the three groups
    html += "<h3>Left Sublist</h3>"
    html += draw_boxes(left, "#93C5FD", comparing)

    html += "<h3>Right Sublist</h3>"
    html += draw_boxes(right, "#C4B5FD", comparing)

    html += "<h3>Merged List</h3>"
    html += draw_boxes(merged, "#86EFAC")

    return html


def next_step(steps, index):

    if index < len(steps) - 1:
        index += 1

    return index, display_step(steps, index)


def previous_step(steps, index):

    if index > 0:
        index -= 1

    return index, display_step(steps, index)


def add_submission(queue):

    new_submission = generate_submission(queue)

    valid, message = validate_submission(new_submission)

    if not valid:
        return (
            queue,
            display_queue(queue),
            message,
            [],
            0,
            "<p>Invalid submission.</p>"
        )

    # Add the new submission
    queue = queue + [new_submission]

    # Record and sort
    steps = []
    queue = merge_sort(queue, steps)

    message = (
        f"Student {new_submission['student_id']} added "
        f"with submission time {new_submission['submitted_at']}."
    )

    return (
        queue,
        display_queue(queue),
        message,
        steps,
        0,
        display_step(steps, 0)
    )


def manual_submission(queue, student_id, submitted_at, file_name):

    new_submission = {
        "student_id": student_id.strip(),
        "submitted_at": submitted_at.strip(),
        "file_name": file_name.strip()
    }

    valid, message = validate_submission(new_submission)

    if not valid:
        raise gr.Error(message)

    # Check for duplicate student IDs
    for submission in queue:
        if submission["student_id"] == new_submission["student_id"]:
            raise gr.Error("Student ID already exists.")

    # Add and sort the submission
    queue = queue + [new_submission]

    steps = []
    queue = merge_sort(queue, steps)

    return (
        queue,
        display_queue(queue),
        "Manual submission successfully added.",
        steps,
        0,
        display_step(steps, 0)
    )


def reset_queue():

    original_submissions = [
        {"student_id": "1001", "submitted_at": "10:45",
         "file_name": "assignment1.py"},

        {"student_id": "1002", "submitted_at": "09:15",
         "file_name": "assignment1.py"},

        {"student_id": "1003", "submitted_at": "11:30",
         "file_name": "assignment1.py"},

        {"student_id": "1004", "submitted_at": "08:20",
         "file_name": "assignment1.py"}
    ]

    steps = []
    queue = merge_sort(original_submissions, steps)

    return (
        queue,
        display_queue(queue),
        "Queue successfully reset.",
        steps,
        0,
        display_step(steps, 0)
    )


with gr.Blocks() as demo:

    gr.Markdown("# TA Grading Queue Organizer")
    gr.Markdown("### Merge Sort Visual Simulator")

    gr.Markdown(
        "Click Add Submission to generate a new student "
        "submission. Use the navigation buttons to explore "
        "how Merge Sort organizes the grading queue."
    )

    # Sort the initial submissions and record the steps
    initial_steps = []
    initial_queue = merge_sort(submissions, initial_steps)

    # Store application data
    queue_state = gr.State(initial_queue)
    steps_state = gr.State(initial_steps)
    index_state = gr.State(0)

    # Automatic submission and reset buttons
    with gr.Row():
        add_button = gr.Button("Add Submission")
        reset_button = gr.Button("Reset Queue")

    # Manual submission section
    gr.Markdown("## Manual Submission")

    with gr.Row():
        student_input = gr.Textbox(
            label="Student ID",
            placeholder="1007"
        )

        time_input = gr.Textbox(
            label="Submission Time (HH:MM)",
            placeholder="14:30"
        )

        file_input = gr.Textbox(
            label="File Name",
            placeholder="assignment1.py"
        )

    manual_button = gr.Button("Add Manual Submission")

    # Display status messages
    status = gr.Textbox(
        label="Status",
        interactive=False
    )

    # Display the sorted grading queue
    queue_table = gr.Dataframe(
        headers=["Student ID", "Submission Time", "File Name"],
        datatype=["str", "str", "str"],
        value=display_queue(initial_queue),
        interactive=False,
        label="Final Sorted Grading Queue"
    )

    # Merge Sort visualization
    gr.Markdown("## Merge Sort Visualization")

    gr.Markdown(
        "Blue = Left sublist | Purple = Right sublist | "
        "Yellow = Comparing | Green = Merged"
    )

    visualization = gr.HTML(
        value=display_step(initial_steps, 0)
    )

    # Navigation buttons
    with gr.Row():
        previous_button = gr.Button("Previous Step")
        next_button = gr.Button("Next Step")

    # Connect automatic submission button
    add_button.click(
        fn=add_submission,
        inputs=[queue_state],
        outputs=[
            queue_state,
            queue_table,
            status,
            steps_state,
            index_state,
            visualization
        ]
    )

    # Connect manual submission button
    manual_button.click(
        fn=manual_submission,
        inputs=[
            queue_state,
            student_input,
            time_input,
            file_input
        ],
        outputs=[
            queue_state,
            queue_table,
            status,
            steps_state,
            index_state,
            visualization
        ]
    )

    # Connect reset button
    reset_button.click(
        fn=reset_queue,
        inputs=[],
        outputs=[
            queue_state,
            queue_table,
            status,
            steps_state,
            index_state,
            visualization
        ]
    )

    # Connect next step button
    next_button.click(
        fn=next_step,
        inputs=[steps_state, index_state],
        outputs=[index_state, visualization]
    )

    # Connect previous step button
    previous_button.click(
        fn=previous_step,
        inputs=[steps_state, index_state],
        outputs=[index_state, visualization]
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )

