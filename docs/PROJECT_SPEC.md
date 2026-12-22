## Problem Statement

A lot of the expense trackers require to be manually added which makes it to be very tedious and a massive pain point for consumers. In order to circumvent this pain point, a consumer takes a picture of a receipt, and the application will automatically takes all important information (store name, date of purchase, items, price), and put it into a database. Then a consumer can ask the chatbot on there expenses, and will reach for the database to answer the user's query.

## Objectives

What do we want to achieve?

1. Develop an AI-powered solution that would automatically extracts relevant information from images of receipts
2. Provide a convenient way for users to understand and analyze their spending habits
3. Provide accurate expense reports using SQL Queries
## Core Functionalities

1. Receipt Parsing
	1. From the input receipt image, it would be preprocessed, and all the important text information will be extracted, and validated.
2. Expense Analysis
	1. The LLM will be used to understand the user's query, do database operations and tools that would satisfy the request, and respond according to the query.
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
- [] AC-04: Users can confirm/reject the parsed receipts
- [] AC-05: The bot can deliver expense analysis reports based on the user's query

### Receipt Parsing

#### Functional Requirements
- [x] FR-01: Receipt Image Upload
	- The user uploads the image into Telegram
- [] FR-02: Image Preprocessing
	- Cleans up the image to maximize the confidence of the LLM's output
- [] FR-03: Optical Character Recognition and AI Extraction
	- Reads all the characters and information within that image
- [] FR-04: Data Validation
	- Ensures that the information extracted from the OCR and AI image extraction is real
- [] FR-05: User Confirmation
	- The user will be able to confirm that all data is valid 
- [] FR-06: Data Storage
	- Once the data is confirmed it is then stored in PostgreSQL

#### Acceptance Criteria
- [x] AC-01: The user can upload receipt images in Telegram
- [x] AC-02: Application accepts HEIC image format
- [x] AC-03: Application accepts JPEG image format
- [x] AC-04: Images are converted into a numpy array format suitable for preprocessing
- [] AC-05: Images are converted into grayscale
- [] AC-06: Image orientation is properly correted to the right order
- [] AC-07: Perspective of photo is properly changed to make it look like a trapezoid
- [] AC-08: Images have improved contrast
- [] AC-09: Images are converted into black and white (Thresholding)
- [] AC-10: Images are sharpened
- [] AC-11: The application extracts the correct information inside the receipt
- [] AC-12: Each item can be properly categorized
- [] AC-13: Extracted data is validated before sending to the user for confirmation
- [] AC-14: User can be able to confirm and edit extracted information

### Expense Analysis

#### Functional 
- [] FR-01: User Input
	- Telegram accepts the user's input and sends it to the LLM
- [] FR-02: LLM Understands User's Query
	- LLM understand the user's query and does the appropriate actions needed to finish the request
- [] FR-03: LLM Creates a SQL Query
	- Creates a SQL Query that would be appropriate to answer the expense related question of the user
- [] FR-04: LLM Uses Tools
	- Once the data has been gathered, extra processing may be needed and the tools will be used to finish the request
- [] FR-05: LLM Response
	- Once the answer has been returned, the LLM responds to the user with the adequate response.
#### Acceptance Criteria
- [] AC-01: User can message the LLM through Telegram
- [] AC-02: LLM can properly understand the user's request
	- It is able to categorize if this is an expense related request
- [] AC-03: LLM can properly create the SQL Query
- [] AC-04: LLM tool picking is always appropriate

## Constraints

1. Receipts being used here are only machine printed receipts
2. Telegram messages that have photos with captions in it, will not be part of the application.
2. This will only be used by a single user
	1. No authentication will be done