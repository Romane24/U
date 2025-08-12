# UItest Project

## Overview
UItest is a Python-based framework designed for automated UI testing using Selenium. This framework provides a structured way to interact with web pages, allowing for efficient testing of web applications.

## Project Structure
The project is organized into several directories and files, each serving a specific purpose:

- **page/**: Contains the `WebPage` class that encapsulates methods for interacting with web pages.
  - `webpage.py`: Defines the `WebPage` class with methods for finding elements, inputting text, clicking elements, and more.

- **tests/**: Contains test cases to verify the functionality of the `WebPage` class.
  - `test_sample.py`: Intended for writing test cases using a testing framework like `unittest` or `pytest`.

- **config/**: Holds configuration settings for the project.
  - `conf.py`: Contains constants and settings related to element locators.

- **utils/**: Provides utility functions and logging capabilities.
  - `logger.py`: Implements logging functionality for debugging and tracking.
  - `times.py`: Contains utility functions related to time management.

- **requirements.txt**: Lists the dependencies required for the project, including Selenium and other necessary packages.

## Setup Instructions
1. **Clone the Repository**: 
   ```bash
   git clone <repository-url>
   cd UItest
   ```

2. **Install Dependencies**: 
   Make sure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Tests**: 
   To execute the test cases, use:
   ```bash
   pytest tests/test_sample.py
   ```

## Usage
To use the framework, you can create instances of the `WebPage` class and call its methods to interact with web elements. For example:
```python
from page.webpage import WebPage

# Assuming 'driver' is a valid Selenium WebDriver instance
page = WebPage(driver)
page.get_url("http://example.com")
page.input_text(("id", "username"), "testuser")
page.is_click(("id", "submit"))
```

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.