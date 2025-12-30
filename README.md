# Google Keep - Appium Python Test Automation

Automated tests for Google Keep Android app using Python, Appium, and Pytest.

## Test Coverage

| Functionality | Tests |
|---------------|-------|
| Create Note | 2 |
| Delete Note | 2 |
| Search Note | 2 |
| Share Note | 2 |

## Quick Start

### Step 1: Install Prerequisites

**Java JDK (required for Android SDK)**
```bash
# Ubuntu/Debian
sudo apt install openjdk-17-jdk

# Arch Linux
sudo pacman -S jdk-openjdk

# Verify
java -version
```

**Node.js (required for Appium)**
```bash
# Using mise (recommended)
mise use node@20

# Or download from https://nodejs.org/

# Verify
node --version
```

**Android SDK**
```bash
# Option 1: Install Android Studio (includes SDK)
# Download from https://developer.android.com/studio

# Option 2: Command-line tools only
# Download from https://developer.android.com/studio#command-tools

# Set environment variables (add to ~/.bashrc or ~/.zshrc)
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

**Python 3.11+**
```bash
# Using mise (recommended)
mise use python@3.11

# Verify
python --version
```

### Step 2: Install Appium

```bash
# Install Appium globally
npm install -g appium

# Install UiAutomator2 driver for Android
appium driver install uiautomator2

# Verify installation
appium --version
```

### Step 3: Set Up Android Emulator

```bash
# List available system images
sdkmanager --list | grep system-images

# Install a system image (example: API 34)
sdkmanager "system-images;android-34;google_apis;x86_64"

# Create an emulator
avdmanager create avd -n TestDevice -k "system-images;android-34;google_apis;x86_64"

# Start the emulator
emulator -avd TestDevice
```

Or use Android Studio:
1. Open Android Studio > Tools > Device Manager
2. Create Device > Select phone > Select system image > Finish
3. Click Play to start emulator

### Step 4: Install Google Keep on Emulator

```bash
# Option 1: Install via adb (if you have the APK)
adb install google-keep.apk

# Option 2: Install via Google Play Store
# Open Play Store on emulator and search for "Google Keep"
```

**Important:** Sign in to Google Keep with a Google account before running tests.

### Step 5: Clone and Set Up Project

```bash
# Clone the repository
git clone <repository-url>
cd appium-keep-test

# Install Python dependencies
pip install -r requirements.txt

# Or using mise
mise exec -- pip install -r requirements.txt
```

### Step 6: Run Tests

**Terminal 1 - Start Appium Server:**
```bash
appium
```

**Terminal 2 - Run Tests:**
```bash
# Verify emulator is running
adb devices

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_create_note.py -v

# Run specific test
pytest tests/test_create_note.py::TestCreateNote::test_create_note_with_title_and_content -v
```

## Project Structure

```
appium-keep-test/
├── config/
│   └── config.py           # Appium capabilities and settings
├── pages/
│   ├── home_page.py        # Home screen page object
│   ├── note_page.py        # Note editing page object
│   └── search_page.py      # Search page object
├── tests/
│   ├── conftest.py         # Pytest fixtures
│   ├── test_create_note.py
│   ├── test_delete_note.py
│   ├── test_search_note.py
│   └── test_share_note.py
├── utils/
│   ├── base_page.py        # Base page class
│   └── driver_factory.py   # Driver creation
├── pytest.ini
├── requirements.txt
└── README.md
```

## Test Cases

### Create Note (`test_create_note.py`)
- `test_create_note_with_title_and_content` - Create note with title and content
- `test_create_note_without_title_with_content` - Create note without title

### Delete Note (`test_delete_note.py`)
- `test_delete_existing_note` - Delete a note and verify removal
- `test_verify_deleted_note_not_in_search` - Verify deleted note not in search

### Search Note (`test_search_note.py`)
- `test_search_existing_note_by_title` - Search for existing note
- `test_search_non_existent_note` - Search for non-existent note

### Share Note (`test_share_note.py`)
- `test_share_note_with_collaborator` - Open note and access share options
- `test_collaborative_editing_after_sharing` - Edit note and verify changes save

## Configuration

Edit `config/config.py` to modify settings:

```python
ANDROID_CAPS = {
    'platformName': 'Android',
    'automationName': 'UiAutomator2',
    'appPackage': 'com.google.android.keep',
    'appActivity': '.activities.BrowseActivity',
    'noReset': True,
}

IMPLICIT_WAIT = 10   # seconds
EXPLICIT_WAIT = 20   # seconds
```

## Troubleshooting

**"adb devices" shows no devices:**
- Ensure emulator is running or device is connected
- Enable USB debugging on physical device

**Appium connection refused:**
- Verify Appium server is running: `appium`
- Check server URL in `config/config.py` (default: `http://localhost:4723`)

**Element not found errors:**
- Google Keep UI may have changed
- Use Appium Inspector to update locators
- Increase `EXPLICIT_WAIT` timeout

**Tests are slow:**
- Use a real device instead of emulator
- Reduce wait times in config
- Close other applications

## Requirements

- Python 3.11+
- Node.js 18+
- Java JDK 17+
- Android SDK
- Appium 2.x
- Android emulator or physical device
- Google Keep app (signed in)
