# AutoPayPlus Mobile App Test Cases

## TC-001: Verify the AutoPayPlus app launches successfully

**Type:** Smoke  
**Priority:** High  

### Preconditions
- Android emulator is running
- AutoPayPlus app is installed

### Steps
1. Open the AutoPayPlus app.
2. Wait for the first screen to load.

### Expected Result
The app launches successfully without crashing.

---

## TC-002: Verify the welcome or landing screen displays correctly

**Type:** UI  
**Priority:** High  

### Preconditions
- App is installed
- App is opened

### Steps
1. Launch the AutoPayPlus app.
2. Observe the first visible screen.

### Expected Result
The landing screen displays clearly with visible text, buttons, and branding elements.

---

## TC-003: Verify the login screen is accessible

**Type:** Functional  
**Priority:** High  

### Preconditions
- App is opened

### Steps
1. Launch the app.
2. Tap the login or sign-in option.

### Expected Result
The login screen opens successfully.

---

## TC-004: Verify required field validation on login

**Type:** Negative  
**Priority:** High  

### Preconditions
- User is on the login screen

### Steps
1. Leave all login fields empty.
2. Tap the login or submit button.

### Expected Result
The app displays validation messages for required fields.

---

## TC-005: Verify invalid login credentials show an error message

**Type:** Negative  
**Priority:** High  

### Preconditions
- User is on the login screen

### Test Data
- Username: invaliduser@test.com
- Password: Invalid123!

### Steps
1. Enter an invalid username.
2. Enter an invalid password.
3. Tap the login or submit button.

### Expected Result
The app displays an error message and does not log the user in.

---

## TC-006: Verify password field masks entered text

**Type:** UI / Security  
**Priority:** Medium  

### Preconditions
- User is on the login screen

### Steps
1. Tap the password field.
2. Enter any password text.

### Expected Result
The password characters are hidden or masked.

---

## TC-007: Verify app navigation controls work correctly

**Type:** Functional  
**Priority:** Medium  

### Preconditions
- App is opened

### Steps
1. Navigate between available screens.
2. Use the back button where available.

### Expected Result
The app navigates correctly and does not freeze or crash.

---

## TC-008: Verify app remains stable after closing and reopening

**Type:** Regression  
**Priority:** Medium  

### Preconditions
- App is installed

### Steps
1. Open the app.
2. Close the app.
3. Reopen the app.

### Expected Result
The app opens successfully and remains stable.