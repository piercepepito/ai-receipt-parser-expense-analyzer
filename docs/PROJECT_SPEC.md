## Problem Statement

A lot of the expense trackers require to be manually added which makes it very tedious and a massive pain point for consumers. In order to circumvent this pain point, a consumer takes a picture of a receipt, and the application will automatically takesall important information (store name, date of purchase, items, price), and put it into a database.

## Objectives

What do we want to achieve?

1. Develop an AI-powered solution that would automatically extracts relevant information from images of receipts

## Core Functionalities

1. Receipt Parsing
	1. From the input receipt image, it would be preprocessed, and all the important text information will be extracted, and validated.

## Requirements

### Observability

#### Functional Requirements
- [x] FR-01: Logging of events
- [x] FR-02: Tracing of events
- [x] FR-03: Metrics and check the overall functionality of the app

#### Acceptance Criteria
- [x] AC-01: A log would show up everytime there is a new event that happened in the app
- [x] AC-02: A trace is recorded for every event that had happened
- [x] AC-03: Aggregated metrics that show up on all the necessary parts of the app to be monitored.

### Database Management

#### Functional Requirements
- [x] FR-01: Database Schema Definition
- [x] FR-02: Database Migration through Alembic
- [x] FR-03: Database connection and Session Management

#### Acceptance Criteria
- [x] AC-01: Creation of schema
- [x] AC-02: Able to migrate database schema using Alembic
- [x] AC-03: Able to create sessions, and close when an operation is done

### Telegram Bot Integration

#### Functional Requirements
- [x] FR-01: The application should let the users interact through Telegram
- [x] FR-02: Users are allowed to send images of their receipts
- [x] FR-03: The bot must support receiving text messages
- [] FR-04: The bot must allow users to confirm or reject the output of the parser
- [] FR-05: The bot must allow users to analyze the expenses

#### Acceptance Criteria
- [x] AC-01: Users can initiate interaction with the bot
- [x] AC-02: The bot can receive text inputs
- [x] AC-03: The bot can receive and process receipt images
- [x] AC-04: Users can confirm/reject the parsed receipts

### Receipt Parsing

#### Functional Requirements
- [x] FR-01: Receipt Image Upload
	- The user uploads the image into Telegram
- [x] FR-02: Optical Character Recognition and AI Extraction
	- Reads all the characters and information within that image
- [x] FR-03: Data Validation
	- Ensures that the information extracted from the OCR and AI image extraction is real
- [x] FR-04: User Confirmation
	- The user will be able to confirm that all data is valid 
- [x] FR-05: Data Storage
	- Once the data is confirmed it is then stored in PostgreSQL

#### Acceptance Criteria
- [x] AC-01: The user can upload receipt images in Telegram
- [x] AC-02: Application accepts HEIC image format
- [x] AC-03: Application accepts JPEG image format
- [x] AC-04: The application extracts the correct information inside the receipt
- [x] AC-05: Extracted data is validated before sending to the user for confirmation
- [x] AC-06: User can be able to confirm or reject extracted information

## Constraints

1. Receipts being used here are only machine printed receipts
2. Telegram messages that have photos with captions in it, will not be part of the application.
2. This will only be used by a single user
	1. No authentication will be done