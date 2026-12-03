# TA Grading Queue Organizer – Merge Sort

## Demo video/gif/screenshot of test

### Gradio Application
![Gradio Application](app_demo.png)

### Merge Sort Comparison
The yellow boxes highlight the submissions being compared.

![Comparison Step](merge_comparison.png)

### Intermediate Merge
The green boxes represent submissions that have been merged
in chronological order.

![Intermediate Merge](merge_step.png)

### Final Sorted Queue
The completed Merge Sort process displays all submissions
from earliest to latest.

![Final Merge](merge_complete.png)
## Problem Breakdown & Computational Thinking

### Problem

TAs will receive submissions for assignments/tests from students
at different times. The application will be designed to sort the
assignments in order from earliest to latest submission time so
that the TA can mark whoever submitted theirs first.

### Algorithm

The algorithm that will be utilised will be Merge Sort to
organize the assignments in ascending order based on when they
were submitted (there will be submission timestamps). I chose
Merge Sort because it has a time complexity of O(n log n),
does not require pre-sorted data, and is a stable sorting algorithm.

### Data Structure

The application uses a list of dictionaries. Each dictionary
represents an individual submission containing a student ID,
submission timestamp, and file name.

### Assumptions

- All submissions must contain valid student IDs, timestamps,
  and file names.
- Timestamps follow a consistent YYYY-MM-DD HH:MM:SS format.
- Submissions with identical timestamps retain their original order.

### Visualization

The application will visually demonstrate how Merge Sort divides
the submissions, compares timestamps, and merges submissions into
order based on time. Highlighted submissions will indicate which
records are currently going through the process.

### Four Pillars of Computational Thinking

- **Decomposition:** Generate student submissions, make sure the
  data is valid, divide the list into smaller sublists, merge
  submissions in chronological order, and display the sorted
  grading queue.

- **Pattern Recognition:** Merge Sort divides the list into two
  separate halves until there is at most one submission per
  sublist. It then compares the timestamps and merges the
  sublists in ascending order.

- **Abstraction:** The algorithm only focuses on submission time
  when sorting, although student IDs and file names will be
  retained and displayed.

- **Algorithm Design:** The student adds a submission through
  the Gradio interface. The application validates the submission,
  adds it to the list, applies Merge Sort, and displays the
  intermediate sorting steps and final chronological grading
  queue. When two submissions have identical timestamps, the
  submission from the left sublist is selected first to preserve
  their original order.

### Flowchart
![TA Grading Queue Flowchart](Cisc121flowchart.png)

## Testing and Verification

### Algorithm Testing

The Merge Sort algorithm was tested using different submission
times, including typical inputs and edge cases. Python's built-in
sorted() function was used only during testing to verify the
correctness of the implemented Merge Sort algorithm.

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Unsorted submissions | Chronological order | Passed |
| Already sorted submissions | Order remains unchanged | Passed |
| Reverse order | Chronological order | Passed |
| Empty list | Empty list returned | Passed |
| Single submission | Submission remains unchanged | Passed |
| Duplicate submission times | All submissions retained in sorted order | Passed |
| Boundary times (00:00 and 23:59) | Earliest to latest | Passed |
| Identical submission times | All submissions retained | Passed |
| Stability test | Original order preserved for equal times | Passed |

### Algorithm Test Results

![Algorithm Test Results](test_results.png)

### Stability Test

The stability test verifies that students with identical
submission times remain in their original relative order.
This is important because the grading queue should preserve
the order in which submissions were added when their times
are identical.

![Stability Test](stability_test.png)

### Graphical User Interface Testing

| Test Case | Expected Result | Actual Result |
|---|---|---|
| Add Submission | Generate and sort a new submission | Passed |
| Manual Submission | Add and sort user-entered data | Passed |
| Next Step | Display the next sorting step | Passed |
| Previous Step | Display the previous sorting step | Passed |
| Reset Queue | Restore the original four submissions | Passed |
| Invalid submission time | Display an error message | Passed |
| Invalid student ID | Reject non-numeric ID | Passed |
| Duplicate student ID | Display an error message | Passed |
| Empty file name | Display an error message | Passed |

### Input Validation

The application validates student IDs, submission times,
and file names before adding submissions to the grading queue.
Invalid submissions are rejected with an error message,
preventing incorrect data from entering the queue.

![Input Validation Error](validation_error.png)

## Steps to Run

### Requirements

- Python 3
- Gradio

### Running the Application Locally

1. Download or clone the GitHub repository.
2. Open the project folder in a terminal.
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open the local URL displayed in the terminal.

### Using the Application

1. Click Add Submission to generate a random student submission.
2. Alternatively, enter submission details manually.
3. View the grading queue ordered by submission time.
4. Use Next Step and Previous Step to explore Merge Sort.
5. Click Reset Queue to restore the original dataset.

### Data Source

All submission records are generated within the application
or entered manually by the user. No external dataset is required.


## Render Link

[Launch the TA Grading Queue Organizer](https://ta-grading-queue-organizer.onrender.com/)

## Author & AI Acknowledgment

### Author

- Name: Daniel Garten
- Course: CISC 121
- University: Queen's University
- Semester: Fall 2026

### AI Acknowledgment

AI assistance was used within the permitted Level 4
guidelines for this project.

ChatGPT was used to assist with:

- Project planning.
- explaining the Merge Sort implementation.
- Generating and reviewing certain Python code.
- Developing the Gradio interface and visual simulation.
- Debugging errors and implementing input validation.
- Creating test cases and reviewing test results.
- Organizing and drafting the README documentation.

I implemented, executed, reviewed, and tested the application
in VS Code using Jupyter Notebook.

### Resources

- CISC 121 Project Guidelines and course materials.
- Gradio documentation: https://www.gradio.app/docs
- Python documentation: https://docs.python.org/3/
- ChatGPT by OpenAI.
