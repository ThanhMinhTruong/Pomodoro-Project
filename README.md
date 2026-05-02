# Terminal Pomodoro Timer

A lightweight, terminal-based productivity tool that implements the Pomodoro technique through custom user intervals. This script handles the automated transition between work and rest periods using a focused countdown system.

## Key Features
*   **Fully Customizable Sessions**: Users define focus time, break length, and the specific number of intervals for their work block.
*   **Automated State Transitions**: Uses nested loop logic to automatically switch from "Focus Time" to "Break Time" once a countdown finishes.
*   **Real-Time Progress Tracking**: Provides a second-by-second countdown in the terminal to keep the user informed of the remaining time in each phase.
*   **Cycle Counter**: Tracks exactly which interval the user is currently on (e.g., "Interval 1 of 4") to help manage long-term focus goals.

## Technical Implementation
*   **Language**: Python
*   **Core Modules**: Utilizes the `time` module for precise 1-second delays during countdown sequences.
*   **Logic Structure**: Implements a three-tier loop system (interval management, work timer, and break timer) to maintain a continuous, uninterrupted flow.
*   **Interactive Input**: Uses standard input streams to allow for on-the-fly configuration of productivity sessions.

## How to Run
1. Ensure you have **Python 3** installed.
2. Download the script.
3. Run the following command in your terminal:
   ```bash
   python your_filename.py
   ```
