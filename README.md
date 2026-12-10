# Mouse Jiggler

This is a simple mouse jiggler application that simulates mouse movement to prevent the computer from going to sleep or
activating the screensaver.
It is written in Python and uses the `pyautogui` library to control the mouse.

Supported platforms include Windows, macOS, and Linux.

## Getting Started

```bash
pip install simple-mouse-jiggler
```

## Usage

To start the mouse jiggler, simply run the following command in your terminal:

```bash
jiggle -t 60
```

## Development

To set up the development environment, clone the repository and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
pip install -e .
```
