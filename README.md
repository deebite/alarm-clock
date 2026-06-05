# Alarm Clock CLI

## Overview

This project is a command-line alarm clock application built in Python.

The goal was not only to implement an alarm clock but also to demonstrate requirement refinement, design decisions, engineering trade-offs, and AI-assisted development.

---

## Requirements Refinement

The original requirement was to build an alarm clock CLI application.

After refining the requirements, the following user needs were identified:

1. Users often schedule alarms on specific days (office, gym, temple, etc.)
2. Users need context for alarms (reminder messages)
3. Users should be able to manage alarms through a simple interface

---

## Features

### Create Alarm

Users can create alarms with:

- Time
- Days
- Reminder Message

Example:

07:00
MON,TUE,WED,THU,FRI
Go To Office

### View Alarms

View all configured alarms.

### Delete Alarm

Delete alarms by ID with confirmation.

### Alarm Triggering

Alarms trigger automatically on the configured day and time.

---

## Design Decisions

### Alarm Model

Used a dataclass to represent an alarm.

### Day-Based Scheduling

Implemented recurring weekly schedules using:

MON,TUE,WED,THU,FRI,SAT,SUN

### Background Monitoring

A daemon thread continuously monitors alarms while the CLI remains responsive.

### Storage

Alarms are stored in memory using a list.

Reason:
- Simpler implementation
- Appropriate for expected scale
- Keeps focus on core functionality

---

## Trade-Offs

### Snooze

Snooze functionality was identified during requirement refinement.

Due to CLI input limitations when using concurrent background threads, snooze was intentionally deferred to keep the implementation simple, reliable, and focused on core functionality.

### Persistence

Alarm persistence was not implemented.

Future enhancement:
- Save alarms to a file
- SQLite
- Cloud storage

---

## Running

```bash
python main.py
```