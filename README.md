Error Handling Server

A prototype REST API developed during a Design Thinking workshop at a Finnish vocational school. The project was created within a limited workshop timeframe to explore solutions for error reporting, monitoring, and management.

⚠️ This is a development prototype. Do not use in production deployments.
Overview

The server provides a simple API for managing errors from connected systems.

Its main features include:

Receiving and storing error reports as JSON files.
Retrieving all currently active errors.
Deactivating errors once they have been resolved.
Waiting for newly reported errors.
Automatically adding additional information and recommended actions to predefined error types.
Server Information
Address: http://192.168.0.101:5000
Framework: Python Flask
Python: 3.10+
API Endpoints
Method	Endpoint	Description
GET	/	Check server status
POST	/errors/send_error	Submit a new error
GET	/errors/get_active_errors	Retrieve active errors
POST	/errors/deactivate_error/<name>	Mark an error as resolved
GET	/errors/wait_for_error	Wait for new errors

All endpoints except / require API key authentication.

Error Handling

Errors are stored as individual JSON files in two directories:

errors/active/ – Currently active errors.
errors/non-active/ – Resolved errors.

When an error is submitted, the server automatically adds a timestamp.

Certain predefined error types (QA_ERROR1 and QA_ERROR2) also receive additional information, including:

Error location.
Identified cause.
Required profession.
Three recommended actions.

This functionality is implemented in assets/quality_error_handler.py.

Project Structure
text
project/
├── app.py
├── assets/
│   ├── auth.py
│   └── quality_error_handler.py
└── errors/
    ├── active/
    └── non-active/

Running the Server

Install Flask:

bash
pip install flask


Start the server:

bash
python app.py


The server will run on port 5000.

Development Notes
Developed as a workshop prototype.
Uses local JSON file storage instead of a database.
Uses API key authentication for error-management endpoints.
New errors are checked every second, with a maximum waiting time of 60 seconds.
Functionality and implementation may be incomplete or subject to change.
Disclaimer

This project was developed as part of an educational Design Thinking workshop. It is an experimental prototype intended for demonstration and development purposes.

It has not been tested, secured, or validated for production use.
