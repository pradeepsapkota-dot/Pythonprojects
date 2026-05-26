"""Nested Dictionary Practice — Text Version
========================================

INSTRUCTIONS
------------
For each task below, build a nested dictionary in Python based on the tables.
Use the exact key names requested. Where topics/tags/keywords are missing, use an empty list [].

--------------------------------------------------------------------
TASK 1 — MUSIC HACKATHON
--------------------------------------------------------------------
Create a nested dictionary named: event

Table 1 — Event Info
Key        | Value
-----------|------------------------
name       | Nordic Music Hack 2025
organizer  | Prof. Niemi
tracks     | AI, IoT, Web

Table 2 — Teams
id  | name        | AI | IoT | Web | tags
----|-------------|----|-----|-----|----------------
t01 | SynthWeave  | 89 | 77  | 94  | audio, dsp
t02 | IoTonic     | 65 | 92  | 73  | sensors
t03 | WebWaves    | 78 | 70  | 96  | music, frontend
t04 | QuietBytes  | 55 | 60  | 58  | —

Requirements
- event has keys: "name", "organizer", "tracks", "teams".
- "tracks" is a list: ["AI", "IoT", "Web"].
- "teams" is a list of dictionaries; each team dictionary has:
  - "id" (str), "name" (str)
  - "scores" (dict): {"AI": <int>, "IoT": <int>, "Web": <int>}
  - "tags" (list of str); if none, use [].

Checks
- Access Web score of t03.
- List teams with IoT score >= 80."""

event={"name": "Nordic Music Hack 2025" , "organizer":"Prof.Niemi",
       "tracks":["AI","IoT","Web"],
       "teams":[
           {"id": "to1",
            "name": "SynthWeave",
            "scores": {"AI":89,"IoT":77,"Web":94},
            "tags":["audio","dsp"]    
         },
           {"id": "to2",
            "name": "IoTonic",
            "scores": {"AI":65,"IoT":92,"Web":73},
            "tags":["sensors"]    
         },
           {"id": "to3",
            "name": "WebWaves",
            "scores": {"AI":78,"IoT":70,"Web":96},
            "tags":["music","forntend"]    
         },
           {"id": "to4",
            "name": "QuietBytes",
            "scores": {"AI":55,"IoT":60,"Web":58},
            "tags":[ ]    
         },
           
           ]
    
    }
print(event)
for team in event["teams"]:
    if team["id"]=="to3":
        print("Web score of to3:", team["scores"] ["Web"])
        
print("Teams with IoT score >=80: ")
for team in event["teams"]:
    if team["scores"] ["IoT"]>=80:
        print("-",team["name"])

"""
--------------------------------------------------------------------
TASK 2 — COURSE GRADEBOOK
--------------------------------------------------------------------
Create a nested dictionary named: course

Table 1 — Course Info
Key     | Value
--------|--------
code    | PY101
teacher | Dr. Lee
exams   | A1, A2, Final

Table 2 — Students
id  | name  | A1 | A2 | Final | interests
----|-------|----|----|-------|---------------------
s01 | Alice | 88 | 92 | 85    | ai, datasci
s02 | Bob   | 75 | 81 | 79    | robotics
s03 | Clara | 90 | 95 | 93    | —
s04 | Dan   | 60 | 72 | 68    | security, networks

Requirements
- course has keys: "code", "teacher", "exams", "students".
- "exams" is a list: ["A1", "A2", "Final"].
- "students" is a list of dictionaries; each has:
  - "id", "name"
  - "scores" (dict): {"A1": <int>, "A2": <int>, "Final": <int>}
  - "interests" (list of str); if none, use [].

Checks
- Print each student’s average score from "scores".
- Find students whose "interests" include "robotics".

--------------------------------------------------------------------
TASK 3 — CITY SCIENCE FAIR
--------------------------------------------------------------------
Create a nested dictionary named: fair

Table 1 — Fair Info
Key        | Value
-----------|-----------------------
title      | City Science Fair 2025
supervisor | Eng. Rivera
tracks     | Physics, Chemistry, Biology

Table 2 — Projects
id  | title                 | Physics | Chemistry | Biology | keywords
----|------------------------|---------|-----------|---------|--------------------
p01 | Resonance Explorer     | 93      | 88        | 80      | oscillation, waves
p02 | Green Catalysts        | 70      | 96        | 74      | catalysis
p03 | Microbial Fuel Cells   | 68      | 72        | 95      | energy, bio
p04 | Static Charge Basics   | 58      | 65        | 60      | —

Requirements
- fair has keys: "title", "supervisor", "tracks", "projects".
- "tracks" is a list: ["Physics", "Chemistry", "Biology"].
- "projects" is a list of dictionaries; each has:
  - "id", "title"
  - "scores" (dict): {"Physics": <int>, "Chemistry": <int>, "Biology": <int>}
  - "keywords" (list of str); if none, use [].

Checks
- Get the Chemistry score for project p02.
- List project titles where Biology >= 90."""
