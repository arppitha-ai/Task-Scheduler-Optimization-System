# Task Scheduler Optimization System

## Project Overview

Task Scheduler Optimization System is a Data Structures and Algorithms (DSA) project that schedules tasks efficiently while respecting dependencies, priorities, deadlines, and resource constraints.

The system demonstrates real-world scheduling concepts used in operating systems, cloud computing, project management software, and enterprise planning systems.

---

## Features

* Task Loading from CSV Files
* Task Validation
* Priority Queue Scheduling (Heap)
* Dependency Management using Graphs
* Topological Sorting
* Resource Allocation
* Execution Timeline Generation
* Deadline Monitoring
* Performance Metrics
* Report Generation

---

## DSA Concepts Used

### Priority Queue (Heap)

Used to process high-priority tasks efficiently.

Complexity:

* Insertion: O(log n)
* Removal: O(log n)

### Graphs

Task dependencies are represented using Directed Acyclic Graphs (DAGs).

Example:

T1 → T2 → T5

### Topological Sorting

Ensures tasks are executed only after dependency completion.

Complexity:

O(V + E)

Where:

* V = Number of Tasks
* E = Number of Dependencies

---

## Project Structure

Task-Scheduler-Optimization-System/

├── data/

├── src/

├── outputs/

├── images/

├── docs/

├── README.md

├── requirements.txt

├── .gitignore

└── main.py

---

## Sample Dataset

Tasks contain:

* Task ID
* Duration
* Deadline
* Priority
* Skill Requirement
* Dependencies

Resources contain:

* Resource ID
* Skills
* Shift Start
* Shift End
* Maximum Working Hours

---

## How To Run

Run:

python3 main.py

---

## Sample Output

===== PERFORMANCE REPORT =====

Total Tasks : 6

On-Time Tasks : 6

Missed Tasks : 0

Success Rate : 100.00%

Average Priority : 3.67

Total Work Hours : 28

---

## Generated Report

Output file:

outputs/schedule_report.txt

Contains:

* Execution Timeline
* Resource Assignment
* Deadline Analysis
* Performance Metrics

---

## Learning Outcomes

Through this project I learned:

* Object-Oriented Programming
* CSV Data Processing
* Heap Data Structure
* Graph Algorithms
* Topological Sorting
* Scheduling Algorithms
* Resource Management
* Performance Evaluation
* GitHub Project Organization

---

## Future Enhancements

* CP-SAT Optimization using OR-Tools
* FastAPI Backend
* React Dashboard
* Gantt Chart Visualization
* What-If Analysis Engine
* Multi-Resource Scheduling

---

## Author

Arppitha R A

DSA Project
