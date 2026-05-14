# Sample Bug Reports Templates

These are sample bug report templates created for portfolio practice. Actual bugs will be documented after hands-on testing is completed.

## BUG-001: Login button remains enabled with empty required fields

### Preconditions
User is on the login screen.

### Steps to Reproduce
1. Open the AutoPayPlus app.
2. Navigate to the login screen.
3. Leave all fields empty.
4. Tap the login button.

### Expected Result
The login button should remain disabled or validation messages should appear.

### Actual Result
The login button remains enabled and allows submission with empty fields.

### Severity
Medium

### Priority
High

### Environment
- Android Emulator
- Pixel 5
- Android platform

---

## BUG-002: App freezes when navigating back from login screen

### Preconditions
User is on the login screen.

### Steps to Reproduce
1. Open the AutoPayPlus app.
2. Navigate to the login screen.
3. Tap the Android back button.

### Expected Result
The app should return to the previous screen normally.

### Actual Result
The app freezes and becomes unresponsive.

### Severity
High

### Priority
High

### Environment
- Android Emulator
- Pixel 5
- Android platform

---

## BUG-003: Password field does not fully mask entered characters

### Preconditions
User is on the login screen.

### Steps to Reproduce
1. Open the AutoPayPlus app.
2. Navigate to the login screen.
3. Enter a password.

### Expected Result
All password characters should be hidden.

### Actual Result
Some characters briefly appear before becoming masked.

### Severity
Medium

### Priority
Medium

### Environment
- Android Emulator
- Pixel 5
- Android platform