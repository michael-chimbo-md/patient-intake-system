# Patient Intake System

**Version:** 0.1.0  
**Status:** Educational prototype  
**Started:** November 27, 2026

## Overview

A Python-based command-line application designed to collect
and display basic patient information.

This project is part of my 100 Days of Code learning journey,
with a focus on applying programming skills to medicine
and clinical informatics.

## Current Features

- Patient demographic data collection.
- Patient identification.
- Chief complaint registration.
- Medical history collection.
- Character count for patient names and identifiers.
- Structured patient summary.

## Technical Concepts Applied

- Variables and variable naming conventions.
- User input and console output.
- String concatenation.
- Type conversion using str().
- Character counting using len().
- Escape sequences and comments.
- Basic debugging and negative testing.

## How to Run

Requires Python 3.

Execute the following command in the project directory:

    python main.py

## Testing

Manual testing identified the following behaviors:

| Test | Result |
|---|---|
| Standard patient registration | Successful |
| Negative age | Accepted without validation |
| Empty sex field | Accepted without validation |
| Leading zeros in patient ID | Preserved |

## Current Limitations

- No input validation.
- No persistent data storage.
- No graphical user interface.
- No authentication or access control.
- Supports one patient per execution.

## Future Development

- Clinical calculations.
- Input validation.
- Multiple patient records.
- Database integration.
- Graphical or web-based interface.

## Disclaimer

This project is intended exclusively for educational
purposes using fictional or synthetic patient data.
It is not validated for clinical use.